import numpy as np
from pennylane import numpy as qml_np

# -----------------------
# Math helpers
# -----------------------


def softmax(logits):
    logits = logits - qml_np.max(logits, axis=1, keepdims=True)
    exp = qml_np.exp(logits)
    return exp / qml_np.sum(exp, axis=1, keepdims=True)


def one_hot(y, n_classes):
    y = np.asarray(y, dtype=int)
    oh = np.zeros((len(y), n_classes))
    oh[np.arange(len(y)), y] = 1.0
    return oh


# -----------------------
# Loss functions
# -----------------------


def cross_entropy_from_logits(logits, y_int):
    probs = softmax(logits)
    eps = 1e-9
    idx = qml_np.arange(len(y_int))
    return -qml_np.mean(qml_np.log(probs[idx, y_int] + eps))


def mse(y_pred, y_true):
    return qml_np.mean((y_pred - y_true) ** 2)


def rmse(y_pred, y_true):
    return qml_np.sqrt(mse(y_pred, y_true))


# -----------------------
# Validation helpers
# -----------------------


def validate_X(X, n_qubits):
    X = np.asarray(X, dtype=float)

    if X.ndim == 1:
        X = X.reshape(1, -1)

    if X.ndim != 2:
        raise ValueError(f"X must be 2D (n_samples, n_qubits). Got {X.shape}")

    if X.shape[1] != n_qubits:
        raise ValueError(f"X must have n_qubits={n_qubits} columns. Got {X.shape[1]}")

    if not np.isfinite(X).all():
        raise ValueError("X contains NaN or Inf values.")

    return X


def validate_y(y, n_samples):
    y = np.asarray(y, dtype=float)

    if y.ndim == 2 and y.shape[1] == 1:
        y = y.reshape(-1)

    if y.ndim != 1:
        raise ValueError(f"y must be 1D or (n,1). Got {y.shape}")

    if y.shape[0] != n_samples:
        raise ValueError(f"X and y must have same number of samples. Got X={n_samples}, y={y.shape[0]}")

    if not np.isfinite(y).all():
        raise ValueError("y contains NaN or Inf values.")

    return y


# -----------------------
# Quantum helpers
# -----------------------


def normalize_shots(shots):
    if shots is None:
        return None

    shots_int = int(shots)

    if shots_int < 0:
        raise ValueError("shots must be None or positive integer")

    return shots_int
