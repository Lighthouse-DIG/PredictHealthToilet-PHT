from __future__ import annotations

import json
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, Optional, Sequence

import numpy as np


def _now_stamp() -> str:
    return datetime.now().strftime("%Y-%m-%d_%H-%M-%S_%f")


def _json_dump(path: Path, obj: Dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, indent=4, ensure_ascii=False)


def _append_jsonl(path: Path, obj: Dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "a", encoding="utf-8") as f:
        f.write(json.dumps(obj, ensure_ascii=False) + "\n")


def _params_to_npz_dict(param_list: Sequence[Any]) -> Dict[str, np.ndarray]:
    # param_list: lista de qml_np.ndarray / np.ndarray
    out = {}
    for i, p in enumerate(param_list):
        out[f"param_layer_{i}"] = np.asarray(p)
    return out


def _try_get_optimizer_state(opt: Any) -> Optional[Dict[str, Any]]:
    """
    Intentamos extraer estado interno del optimizador.
    OJO: PennyLane puede cambiar atributos internos entre versiones.
    Guardamos lo que exista.
    """
    state = {}
    for k in ("t", "_t", "m", "_m", "v", "_v", "beta1", "beta2", "stepsize", "eps"):
        if hasattr(opt, k):
            val = getattr(opt, k)
            # Convertimos arrays a list/ndarray serializable
            if isinstance(val, (np.ndarray,)):
                state[k] = val.tolist()
            else:
                try:
                    state[k] = np.asarray(val).tolist()
                except Exception:
                    state[k] = val
    return state or None


@dataclass
class ExecutionRecorder:
    root_dir: Path
    execution_id: str

    @property
    def run_dir(self) -> Path:
        return self.root_dir / self.execution_id

    @property
    def checkpoints_dir(self) -> Path:
        return self.run_dir / "checkpoints"

    @property
    def events_path(self) -> Path:
        return self.run_dir / "events.jsonl"

    @property
    def meta_path(self) -> Path:
        return self.run_dir / "meta.json"

    def init_run(self, meta: Dict[str, Any]) -> None:
        meta = dict(meta)
        meta.setdefault("execution_id", self.execution_id)
        meta.setdefault("created_at", datetime.now().isoformat())
        _json_dump(self.meta_path, meta)

    def log_event(self, event: Dict[str, Any]) -> None:
        e = dict(event)
        e.setdefault("ts", datetime.now().isoformat())
        _append_jsonl(self.events_path, e)

    def save_checkpoint(
        self,
        *,
        step: int,
        epoch: int,
        params: Sequence[Any],
        cost: Optional[float] = None,
        opt: Optional[Any] = None,
        rng_state: Optional[Dict[str, Any]] = None,
        extra: Optional[Dict[str, Any]] = None,
    ) -> Path:
        ckpt_dir = self.checkpoints_dir / f"epoch_{epoch:05d}_step_{step:05d}"
        ckpt_dir.mkdir(parents=True, exist_ok=True)

        # 1) params
        np.savez(ckpt_dir / "weights.npz", **_params_to_npz_dict(params))

        # 2) info
        info: Dict[str, Any] = {
            "epoch": int(epoch),
            "step": int(step),
            "cost": None if cost is None else float(cost),
        }

        if opt is not None:
            info["optimizer_state"] = _try_get_optimizer_state(opt)

        if rng_state is not None:
            info["rng_state"] = rng_state

        if extra:
            info["extra"] = extra

        _json_dump(ckpt_dir / "checkpoint.json", info)

        # 3) evento
        self.log_event(
            {
                "type": "checkpoint",
                "epoch": int(epoch),
                "step": int(step),
                "cost": info["cost"],
                "path": str(ckpt_dir),
            }
        )

        return ckpt_dir

    @staticmethod
    def new(root_dir: Path) -> "ExecutionRecorder":
        root_dir = Path(root_dir)
        execution_id = _now_stamp()
        return ExecutionRecorder(root_dir=root_dir, execution_id=execution_id)
