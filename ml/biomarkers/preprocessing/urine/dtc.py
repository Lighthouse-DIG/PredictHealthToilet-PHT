import argparse
import ast
from pathlib import Path
import pandas as pd
import numpy as np


from storage.reader import read_internal_pandas
from storage.writer import write_pandas_df


F_cols = [
    "f0","f1","f2","f3","f4","f5","f6","f7",
    "conductivity"
]

cols_to_drop = [
    "f0","f1","f2","f3","f4","f5","f6","f7",
    "conductivity",
    "filter_f0",
    "filter_f0","filter_f1","filter_f2","filter_f3",
    "filter_f4","filter_f5","filter_f6","filter_f7"
]

cols_to_process = [f'median_f{i}' for i in range(8)]

def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser("color_space_methods")
    parser.add_argument("--target_column", type=str, required=True, help="Target column name.")
    parser.add_argument("--input_statistic_features_file", type=str, required=True, help="Path to the statistic features file.")
    parser.add_argument("--output_dtc_path", type=str, required=True, help="Path to the output dtc space methods file path.")

    return parser.parse_args()



# Try to use SciPy (faster/more accurate); fall back to a simple implementation
try:
    from scipy.fft import dct as scipy_dct, idct as scipy_idct
    _HAVE_SCIPY = True
except Exception:
    _HAVE_SCIPY = False


# =========================
# Columns to process
# =========================


# ---------- 1) Robust parsing ----------
def parse_array(x):
    if x is None or (isinstance(x, float) and np.isnan(x)):
        return np.array([], dtype=float)

    if isinstance(x, np.ndarray):
        return x.astype(float, copy=False)

    if isinstance(x, (list, tuple)):
        return np.asarray(x, dtype=float)

    if isinstance(x, str):
        s = x.strip()
        if s == "" or s.lower() in {"nan", "none", "null"}:
            return np.array([], dtype=float)
        try:
            v = ast.literal_eval(s)
            return np.asarray(v, dtype=float)
        except Exception:
            s = s.replace("[","").replace("]","").replace("(","").replace(")","").replace(";"," ").replace(","," ")
            parts = [p for p in s.split() if p]
            return np.asarray(parts, dtype=float)

    try:
        return np.asarray([x], dtype=float)
    except Exception:
        return np.array([], dtype=float)


# ---------- 2) Utilities: resample to fixed length ----------
def resample_1d(y, n_out: int):
    y = np.asarray(y, dtype=float)
    n = y.size
    if n_out <= 0:
        return np.array([], dtype=float)
    if n == 0:
        return np.zeros(n_out, dtype=float)
    if n == 1:
        return np.full(n_out, float(y[0]), dtype=float)

    x_old = np.linspace(0.0, 1.0, n)
    x_new = np.linspace(0.0, 1.0, n_out)
    return np.interp(x_new, x_old, y).astype(float, copy=False)


# ---------- 3) DCT/IDCT ----------
def _dct_ortho(y):
    y = np.asarray(y, dtype=float)
    if _HAVE_SCIPY:
        return scipy_dct(y, type=2, norm="ortho")
    n = y.size
    if n == 0:
        return y
    k = np.arange(n)[:, None]
    i = np.arange(n)[None, :]
    M = np.cos(np.pi * (i + 0.5) * k / n)
    alpha = np.ones(n)
    alpha[0] = 1 / np.sqrt(2)
    return np.sqrt(2 / n) * (alpha[:, None] * (M @ y))

def _idct_ortho(c):
    c = np.asarray(c, dtype=float)
    if _HAVE_SCIPY:
        return scipy_idct(c, type=2, norm="ortho")
    n = c.size
    if n == 0:
        return c
    k = np.arange(n)[:, None]
    i = np.arange(n)[None, :]
    M = np.cos(np.pi * (k) * (i + 0.5) / n)
    alpha = np.ones(n)
    alpha[0] = 1 / np.sqrt(2)
    return np.sqrt(2 / n) * (M.T @ (alpha * c))


# ---------- 4) Pre-DCT normalization ----------
def normalize_1d(y, mode="sumabs", eps=1e-12):
    """
    mode:
      - "sumabs": y / (sum(|y|) + eps)
      - "l2":     y / (||y||_2 + eps)
      - None:     no normalization
    """
    y = np.asarray(y, dtype=float)
    if y.size == 0:
        return y
    if mode is None:
        return y
    if mode == "sumabs":
        denom = float(np.sum(np.abs(y))) + eps
        return y / denom
    if mode == "l2":
        denom = float(np.linalg.norm(y)) + eps
        return y / denom
    raise ValueError("normalize mode must be one of: None, 'sumabs', 'l2'")


# ---------- 5) DCT denoising (low-pass) ----------
def dct_denoise(y, keep_k=None, keep_frac=0.25):
    y = np.asarray(y, dtype=float)
    n = y.size
    if n < 8:
        return y.copy()

    c = _dct_ortho(y)

    if keep_k is None:
        keep_k = int(np.ceil(max(1e-9, keep_frac) * n))
    keep_k = int(np.clip(keep_k, 1, n))

    c_f = c.copy()
    c_f[keep_k:] = 0.0
    y_hat = _idct_ortho(c_f)
    return y_hat[:n]


# ---------- 6) Features in the DCT domain ----------
def dct_features(
    y,
    resample_to: int = 64,
    normalize_mode: str = "sumabs",   # NEW: "sumabs" or "l2" or None
    keep_k_denoise: int = None,
    keep_frac_denoise: float = 0.25,
    n_coeffs: int = 16,
    eps: float = 1e-12
):
    y = np.asarray(y, dtype=float)
    out = {}

    n0 = int(y.size)
    out["n_raw"] = n0
    out["is_empty"] = int(n0 == 0)
    out["is_short"] = int(0 < n0 < 8)

    # Empty/short case
    if n0 < 8:
        out.update({
            "n_used": 0,
            "den_mean": 0.0, "den_std": 0.0, "den_min": 0.0, "den_max": 0.0,
            "den_slope": 0.0, "den_area": 0.0,
            "dct_entropy": 0.0, "dct_ratio_hf_lf": 0.0,
            # NEW:
            "shape_c1_c0": 0.0, "shape_c2_c0": 0.0,
            "E_rel_lf": 0.0, "E_rel_hf": 0.0
        })
        for k in range(n_coeffs):
            out[f"c{k}"] = 0.0
            out[f"E_c{k}"] = 0.0
        return out

    # 1) Resample for comparability
    y_rs = resample_1d(y, resample_to) if resample_to is not None else y
    out["n_used"] = int(y_rs.size)

    # 2) Normalize BEFORE DCT (NEW)
    y_norm = normalize_1d(y_rs, mode=normalize_mode, eps=eps)

    # 3) Denoise in the DCT domain (low-pass)
    y_den = dct_denoise(y_norm, keep_k=keep_k_denoise, keep_frac=keep_frac_denoise)

    # 4) Stats of the denoised signal (normalized + denoised)
    out["den_mean"]  = float(np.mean(y_den))
    out["den_std"]   = float(np.std(y_den))
    out["den_min"]   = float(np.min(y_den))
    out["den_max"]   = float(np.max(y_den))
    out["den_slope"] = float((y_den[-1] - y_den[0]) / (len(y_den) - 1))
    out["den_area"]  = float(np.trapezoid(y_den, dx=1.0))

    # 5) DCT coefficients of the denoised signal
    c = _dct_ortho(y_den)
    m = int(min(max(1, n_coeffs), c.size))
    c_low = c[:m]

    # Coefficients as features
    for k in range(n_coeffs):
        out[f"c{k}"] = float(c[k]) if k < c.size else 0.0

    # Per-coefficient energies (low freqs)
    E = np.square(c_low).astype(float, copy=False)
    for k in range(n_coeffs):
        out[f"E_c{k}"] = float(E[k]) if k < E.size else 0.0

    # Spectral entropy (over low freqs)
    totalE = float(np.sum(E)) + eps
    p = E / totalE
    out["dct_entropy"] = float(-np.sum(p * np.log(p + eps)))

    # HF/LF ratio in low freqs (maintaining previous logic)
    if E.size >= 3:
        cut = int(np.floor(2 * E.size / 3))
        lf = float(np.sum(E[:cut]))
        hf = float(np.sum(E[cut:]))
    else:
        lf = float(np.sum(E))
        hf = 0.0
    out["dct_ratio_hf_lf"] = float(hf / (lf + eps))

    # =========================
    # NEW: shape features c1/c0, c2/c0
    # =========================
    c0 = float(c[0]) if c.size > 0 else 0.0
    c1 = float(c[1]) if c.size > 1 else 0.0
    c2 = float(c[2]) if c.size > 2 else 0.0
    denom_c0 = c0 if abs(c0) > eps else np.nan
    out["shape_c1_c0"] = float(c1 / denom_c0) if np.isfinite(denom_c0) else 0.0
    out["shape_c2_c0"] = float(c2 / denom_c0) if np.isfinite(denom_c0) else 0.0

    # =========================
    # NEW: low vs high relative energy (over available low freqs)
    # Define LF = first half of E, HF = second half
    # =========================
    if E.size >= 2:
        mid = E.size // 2
        E_lf = float(np.sum(E[:mid]))
        E_hf = float(np.sum(E[mid:]))
    else:
        E_lf = float(np.sum(E))
        E_hf = 0.0

    out["E_rel_lf"] = float(E_lf / totalE)
    out["E_rel_hf"] = float(E_hf / totalE)

    return out


# ---------- 7) Builder ----------
def build_dct_feature_df_only(
    df: pd.DataFrame,
    F_cols,
    resample_to: int = 64,
    normalize_mode: str = "sumabs",   # NEW
    keep_k_denoise: int = None,
    keep_frac_denoise: float = 0.25,
    n_coeffs: int = 16,
    keep_other_numeric: bool = True
):
    df2 = df.copy()

    # Parse arrays once
    for c in F_cols:
        df2[c] = df2[c].map(parse_array)

    feat_frames = []
    for c in F_cols:
        feats = df2[c].map(lambda arr: dct_features(
            arr,
            resample_to=resample_to,
            normalize_mode=normalize_mode,
            keep_k_denoise=keep_k_denoise,
            keep_frac_denoise=keep_frac_denoise,
            n_coeffs=n_coeffs
        ))
        feats_df = pd.DataFrame(list(feats.values), index=df2.index).add_prefix(f"{c}_")
        feat_frames.append(feats_df)

    features_df = pd.concat(feat_frames, axis=1)

    if keep_other_numeric:
        keep_numeric = df2.select_dtypes(include=[np.number]).columns.tolist()
        keep_numeric = [c for c in keep_numeric if c not in F_cols]
        return pd.concat([df2[keep_numeric], features_df], axis=1)

    return features_df


def main():
    args = parse_args()
    input_color_space_methods_path = Path(args.input_statistic_features_file)
    output_dtc_path = Path(args.output_dtc_path)

    # Read the water data from the pickle file
    urine_data = read_internal_pandas(input_color_space_methods_path)
 
       # Apply the function
    urine_data = build_dct_feature_df_only(
        urine_data,
        F_cols=F_cols,
        resample_to=64,
        normalize_mode="sumabs",  # o "l2"
        keep_frac_denoise=0.25,
        n_coeffs=16,
        keep_other_numeric=True
    )

    urine_data = urine_data.drop(columns=cols_to_drop, errors="ignore")
    target_column=args.target_column
    if target_column in urine_data.columns:
        cols = [c for c in urine_data.columns if c != target_column] + [target_column]
        urine_data = urine_data[cols]

    write_pandas_df(urine_data, output_dtc_path)

if __name__ == "__main__":
    main()
