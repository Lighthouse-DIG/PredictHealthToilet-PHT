import argparse
import os
import time
from pathlib import Path
from typing import List


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser("archive_processed_blobs")

    p.add_argument("--files_manifest", type=str, required=True,
                   help="Path to a text file with relative blob paths (one per line).")
    p.add_argument("--predictions_file", type=str, required=True,
                   help="Local path to predictions output (used to ensure inference completed).")

    p.add_argument("--archive_enabled", type=str, default="false",
                   help="If true, archive processed blobs to another folder.")

    p.add_argument("--source_container", type=str, required=True,
                   help="Source container name with the inference blobs.")
    p.add_argument("--source_prefix", type=str, default="",
                   help="Prefix inside the source container for inference blobs.")
    p.add_argument("--archive_prefix", type=str, default="",
                   help="Prefix inside the container to move processed blobs to. If empty, uses '<source_prefix>_processed' or 'processed'.")
    p.add_argument("--archive_suffix", type=str, default="processed",
                   help="Suffix to append to archived filenames (before extension).")
    p.add_argument("--archive_delete_source", type=str, default="true",
                   help="If true, delete source blobs after successful copy.")

    p.add_argument("--copy_timeout_seconds", type=int, default=120,
                   help="Max seconds to wait for each copy operation.")
    return p.parse_args()


def _str2bool(value: str) -> bool:
    if isinstance(value, bool):
        return value
    v = str(value).strip().lower()
    if v in {"true", "1", "yes", "y", "t"}:
        return True
    if v in {"false", "0", "no", "n", "f"}:
        return False
    raise ValueError(f"Invalid boolean value: {value}")


def _join_posix(*parts: str) -> str:
    cleaned = [p.strip("/") for p in parts if p]
    return "/".join(cleaned)


def _append_suffix(filename: str, suffix: str) -> str:
    if not suffix:
        return filename
    base, ext = os.path.splitext(filename)
    base_l = base.lower()
    suffix_l = suffix.lower()
    if base_l.endswith(f"_{suffix_l}") or base_l.endswith(f".{suffix_l}") or base_l.endswith(suffix_l):
        return filename
    return f"{base}_{suffix}{ext}"


def _load_manifest(path: Path) -> List[str]:
    if not path.exists():
        raise FileNotFoundError(f"Manifest not found: {path}")
    lines = [ln.strip() for ln in path.read_text(encoding="utf-8").splitlines()]
    return [ln for ln in lines if ln]


def _ensure_predictions_ready(predictions_path: Path) -> None:
    if not predictions_path.exists():
        raise FileNotFoundError(f"Predictions file not found: {predictions_path}")


def _get_container_client(source_container: str):
    """
    Production mode: only AZURE_STORAGE_CONNECTION_STRING.
    Keeps auth simple and avoids AAD/RBAC surprises in AML compute.
    """
    try:
        from azure.storage.blob import BlobServiceClient
    except Exception as exc:
        raise RuntimeError("Missing dependency: azure-storage-blob") from exc

    conn_str = (os.getenv("AZURE_STORAGE_CONNECTION_STRING") or "").strip()
    if not conn_str:
        raise RuntimeError(
            "AZURE_STORAGE_CONNECTION_STRING is not set. "
            "Set it as an environment variable in the AML job (recommended via secret/CI), "
            "or switch to Managed Identity + RBAC."
        )

    # Do NOT print conn_str (secret).
    svc = BlobServiceClient.from_connection_string(conn_str)
    return svc.get_container_client(source_container)


def _archive_blobs(
    rel_paths: List[str],
    source_container: str,
    source_prefix: str,
    archive_prefix: str,
    archive_suffix: str,
    delete_source: bool,
    copy_timeout_seconds: int,
) -> None:
    from azure.core.exceptions import HttpResponseError, ResourceNotFoundError

    container_client = _get_container_client(source_container)

    src_prefix = source_prefix.strip("/")
    if not archive_prefix:
        archive_prefix = f"{src_prefix}_processed" if src_prefix else "processed"
    dst_prefix = archive_prefix.strip("/")

    print(f"[archive] Using container='{source_container}', source_prefix='{src_prefix}', archive_prefix='{dst_prefix}'")

    for rel_path in rel_paths:
        rel_dir = os.path.dirname(rel_path)
        rel_name = os.path.basename(rel_path)
        archived_name = _append_suffix(rel_name, archive_suffix)

        source_blob_name = _join_posix(src_prefix, rel_path)
        archive_blob_name = _join_posix(dst_prefix, rel_dir, archived_name)

        source_blob = container_client.get_blob_client(source_blob_name)
        dest_blob = container_client.get_blob_client(archive_blob_name)

        # Fail if destination exists (protect against overwrites)
        try:
            if dest_blob.exists():
                raise RuntimeError(f"Destination already exists: {archive_blob_name}")
        except HttpResponseError as e:
            raise RuntimeError(
                f"Failed to check existence for {archive_blob_name}. "
                f"Likely permissions/network issue."
            ) from e

        # Copy: try server-side copy; if it fails, fallback to download+upload
        copied = False
        try:
            dest_blob.start_copy_from_url(source_blob.url, requires_sync=True)
            copied = True
        except Exception:
            copied = False

        if not copied:
            try:
                stream = source_blob.download_blob()
                dest_blob.upload_blob(stream.chunks(), overwrite=False)
                copied = True
            except ResourceNotFoundError as e:
                raise FileNotFoundError(f"Source blob not found: {source_blob_name}") from e
            except HttpResponseError as e:
                raise RuntimeError(f"Fallback copy failed {source_blob_name} -> {archive_blob_name}") from e

        # Confirm copy (extra safety)
        deadline = time.time() + max(5, int(copy_timeout_seconds))
        while True:
            props = dest_blob.get_blob_properties()
            copy_obj = getattr(props, "copy", None)
            status = copy_obj.status if copy_obj else "success"
            if status == "success":
                break
            if status in {"aborted", "failed"}:
                raise RuntimeError(f"Copy failed {source_blob_name} -> {archive_blob_name}")
            if time.time() > deadline:
                raise TimeoutError(f"Timed out waiting for copy on {archive_blob_name}")
            time.sleep(1)

        if delete_source:
            source_blob.delete_blob()
            print(f"[archive] Moved: {source_blob_name} -> {archive_blob_name}")
        else:
            print(f"[archive] Copied (source kept): {source_blob_name} -> {archive_blob_name}")


def main() -> None:
    args = parse_args()

    if not _str2bool(args.archive_enabled):
        print("[archive] Archiving disabled; skipping.")
        return

    _ensure_predictions_ready(Path(args.predictions_file))

    rel_paths = _load_manifest(Path(args.files_manifest))
    if not rel_paths:
        print("[archive] Manifest is empty; nothing to archive.")
        return

    _archive_blobs(
        rel_paths=rel_paths,
        source_container=args.source_container.strip(),
        source_prefix=(args.source_prefix or "").strip(),
        archive_prefix=(args.archive_prefix or "").strip(),
        archive_suffix=(args.archive_suffix or "").strip(),
        delete_source=_str2bool(args.archive_delete_source),
        copy_timeout_seconds=args.copy_timeout_seconds,
    )


if __name__ == "__main__":
    main()
