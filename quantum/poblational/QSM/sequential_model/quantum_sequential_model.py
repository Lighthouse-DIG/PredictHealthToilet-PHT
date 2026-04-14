from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path
from typing import Any, List, Optional, Sequence, Tuple, Union

import numpy as np
import pennylane as qml
from pennylane import numpy as qml_np

from vendor.local_simulator import LocalSimulator
from sequential_model.layers.base_layer import BaseLayer
from sequential_model.output_layer.output_layer import OutputLayer
from sequential_model.utils.utils import cross_entropy_from_logits, mse, normalize_shots, rmse, softmax, validate_X, validate_y

ArrayLike = Union[np.ndarray, qml_np.ndarray]


class QuantumSequentialModel:
    """
    Quantum sequential model composed of a list of quantum layers followed by
    a measurement/output layer.
    """

    def __init__(
        self,
        n_qubits: int,
        layer_list: List[BaseLayer],
        output_layer: OutputLayer,
        *,
        loss_name="rmse",
        n_classes=None,
        random_seed: Optional[int] = None,
        shots: Optional[int] = 100,
    ):
        self.n_qubits = int(n_qubits)
        self.layer_list = list(layer_list)
        self.output_layer = output_layer
        self.loss_name = loss_name
        self.n_classes = n_classes

        self._vendor = LocalSimulator()
        self._shots: Optional[int] = shots
        self._X: Optional[np.ndarray] = None
        self._y: Optional[np.ndarray] = None

        # Model-scoped RNG for reproducible parameter initialization
        self._rng = np.random.default_rng(random_seed)

        self._initialize_layers()
        self._initialize_layer_rngs()

        # One parameter tensor per layer
        self.param_list: List[qml_np.ndarray] = [layer.get_initial_params() for layer in self.layer_list]

    def _initialize_layer_rngs(self) -> None:
        """Inject the model RNG into all layers that support RNG injection."""
        for layer in self.layer_list:
            # BaseLayer has set_rng after our refactor; keep hasattr for backward compat
            if hasattr(layer, "set_rng"):
                layer.set_rng(self._rng)

    def _initialize_layers(self) -> None:
        """Initialize all layers with the correct number of qubits."""
        for layer in self.layer_list:
            layer.initialize(n_qubits=self.n_qubits)

    def _compute_loss(self, y_pred, y_true):
        ln = self.loss_name.lower()
        if ln == "rmse":
            return rmse(y_pred, y_true)
        if ln == "mse":
            return mse(y_pred, y_true)
        if ln in ("cross_entropy", "ce"):
            return cross_entropy_from_logits(y_pred, y_true)
        raise ValueError(f"Unknown loss_name={self.loss_name}")

    # -------------------------
    # Quantum circuit
    # -------------------------
    def circuit(self, param_list: Sequence[qml_np.ndarray], x: ArrayLike):
        """
        Build the quantum circuit by sequentially applying all layers,
        followed by the output layer measurement.
        """
        for layer, params in zip(self.layer_list, param_list):
            if layer.is_input_needed:
                layer.circuit(x, params)
            else:
                layer.circuit(params)
        return self.output_layer.circuit()

    # -------------------------
    # Forward / prediction
    # -------------------------
    def _forward_one(self, x: np.ndarray, params: Sequence[qml_np.ndarray]) -> float:
        """Forward pass for a single input sample."""
        if self._vendor is None:
            raise ValueError("Vendor not set. Provide it in fit(...) or predict(...).")

        raw = self._vendor.run_circuit(
            self.circuit,
            qubits=self.n_qubits,
            shots=self._shots,
            params={"param_list": params, "x": qml_np.asarray(x)},
        )
        y_hat = self.output_layer.interpret_output(raw)
        return float(y_hat)

    def predict(self, X: np.ndarray, vendor: LocalSimulator, shots: Optional[int] = None):
        Xv = validate_X(X, self.n_qubits)
        shots_n = normalize_shots(shots)

        preds = []
        for x in Xv:
            out = vendor.run_circuit(
                self.circuit,
                qubits=self.n_qubits,
                shots=shots_n,
                params={"param_list": self.param_list, "x": x},
            )

            # out can be a scalar or a list/tuple of expvals
            if isinstance(out, (list, tuple)):
                # convert to 1D qml_np array of floats/tensors (NOT regular numpy)
                out = qml_np.stack([qml_np.asarray(v) for v in out])
            else:
                out = qml_np.asarray(out)

            preds.append(out)

        # If vector-valued: stack -> (N, C). If scalar: stack -> (N,)
        try:
            return qml_np.stack(preds)
        except Exception:
            # fallback si son escalares
            return qml_np.asarray(preds)

    # -------------------------
    # Loss (RMSE) – IMPORTANT: *params
    # -------------------------
    def _rmse_cost(self, *params: qml_np.ndarray) -> qml_np.ndarray:
        """
        Root Mean Squared Error (RMSE) loss.

        Parameters are accepted as separate arguments (*params) so that
        PennyLane can correctly detect them as trainable variables.
        """
        if self._vendor is None or self._X is None or self._y is None:
            raise ValueError("Model not ready for training. Call fit(...) first.")

        param_list = list(params)

        err = qml_np.array(0.0)
        n = int(self._X.shape[0])

        for x_i, y_i in zip(self._X, self._y):
            raw = self._vendor.run_circuit(
                self.circuit,
                qubits=self.n_qubits,
                shots=self._shots,
                params={"param_list": param_list, "x": qml_np.asarray(x_i)},
            )
            y_hat = self.output_layer.interpret_output(raw)
            err = err + (y_hat - y_i) ** 2

        return qml_np.sqrt(err / float(n))

    # -------------------------
    # Training
    # -------------------------
    def fit(
        self,
        X: np.ndarray,
        y: np.ndarray,
        vendor: LocalSimulator,
        shots: Optional[int] = 100,
        max_epochs: int = 100,
        optimizer_stepsize: float = 0.15,
        optimizer_beta1: float = 0.8,
        optimizer_beta2: float = 0.85,
        random_seed: Optional[Any] = None,
        reset_parameters: bool = False,
        verbose: bool = True,
        loss_name: str = "rmse",
        n_classes: Optional[int] = None,  # Only for cross_entropy
    ) -> "QuantumSequentialModel":
        """Train the model using the Adam optimizer."""
        # (1) Set vendor/shots first (these define how the circuit runs)
        self._vendor = vendor
        self._shots = normalize_shots(shots)

        # (2) Validate and store training data
        Xv = validate_X(X, self.n_qubits)

        # For RMSE/MSE: y can be a float (regression) or {-1, +1} (binary)
        # For cross_entropy: y must be an integer (labels)
        if loss_name.lower() in ("cross_entropy", "ce"):
            yv = np.asarray(y, dtype=int)
            if yv.ndim != 1:
                raise ValueError("For cross_entropy, y must be 1D integer class labels (N,).")
            if n_classes is None:
                n_classes = int(np.max(yv)) + 1
            if np.min(yv) < 0 or np.max(yv) >= int(n_classes):
                raise ValueError(f"y labels must be in [0, {int(n_classes) - 1}] for n_classes={n_classes}.")
        else:
            yv = validate_y(y, n_samples=Xv.shape[0])

        self._X, self._y = Xv, yv

        # (3) Reproducibility: if a seed is provided, re-seed the model RNG
        #     and re-initialize parameters deterministically.
        # (3) Reproducibilidad: si seed está definido, re-seedea RNG
        if random_seed is not None:
            self._rng = np.random.default_rng(int(random_seed))

            if hasattr(self, "_initialize_layer_rngs"):
                self._initialize_layer_rngs()
            else:
                # Backward-compatible fallback
                for layer in self.layer_list:
                    if hasattr(layer, "set_rng"):
                        layer.set_rng(self._rng)

            if reset_parameters:
                # Only if you want to train from scratch in a reproducible way
                self.param_list = [layer.get_initial_params() for layer in self.layer_list]

        # (4) Optimizer
        opt = qml.AdamOptimizer(
            stepsize=float(optimizer_stepsize),
            beta1=float(optimizer_beta1),
            beta2=float(optimizer_beta2),
            eps=1e-8,
        )

        # Pass parameters as separate arguments (*params)
        params_tuple: Tuple[qml_np.ndarray, ...] = tuple(self.param_list)

        # ---------- Helpers (qml.numpy-friendly) ----------
        def _loss(pred, y_true):
            ln = loss_name.lower()
            if ln == "rmse":
                return qml_np.sqrt(qml_np.mean((pred - y_true) ** 2))
            if ln == "mse":
                return qml_np.mean((pred - y_true) ** 2)
            if ln in ("cross_entropy", "ce"):
                # pred esperado: logits (N, C)
                logits = pred
                if logits.ndim != 2:
                    raise ValueError("For cross_entropy, model predictions must be 2D logits with shape (N, C).")
                probs = softmax(logits)
                eps = 1e-9
                idx = qml_np.arange(y_true.shape[0])
                return -qml_np.mean(qml_np.log(probs[idx, y_true] + eps))
            raise ValueError(f"Unknown loss_name={loss_name}")

        def _predict_with_params(*params):
            # params: tuple of layer params in the same order as self.param_list
            self.param_list = list(params)
            return self.predict(self._X, vendor=self._vendor, shots=self._shots)

        def _cost_fn(*params):
            pred = _predict_with_params(*params)
            # pred can be (N,) or (N, C). We convert to qml_np for stability.
            pred = qml_np.asarray(pred)
            y_true = qml_np.asarray(self._y)
            return _loss(pred, y_true)

        print(f"The initial cost is: {_cost_fn(*params_tuple)}")

        # ---------- Training loop ----------
        global_step = 0
        for epoch in range(int(max_epochs)):
            new_params, cost_val = opt.step_and_cost(_cost_fn, *params_tuple)
            params_tuple = tuple(new_params)
            self.param_list = list(params_tuple)

            global_step += 1

            # cv = float(np.asarray(cost_val))
            cv = float(qml.math.toarray(cost_val).reshape(()))

            if verbose:
                print(f"Epoch {epoch + 1}/{int(max_epochs)} - {loss_name.upper()}: {cv:.6f}")

        return self

    def to_dict(self) -> dict:
        return {
            "model_type": "QuantumSequentialModel",
            "format_version": "1.0",
            "created_at": datetime.now().isoformat(),
            "n_qubits": self.n_qubits,
            "loss_name": self.loss_name,
            "n_classes": self.n_classes,
            "shots": self._shots,
            "layers": [layer.to_dict() for layer in self.layer_list],
            "output_layer": self.output_layer.to_dict(),
        }

    def to_json(self, folder_path: Path):

        folder_path = Path(folder_path)
        folder_path.mkdir(parents=True, exist_ok=True)

        # ---------- Save weights ----------
        param_dict = {f"param_layer_{i}": np.asarray(current_params) for i, current_params in enumerate(self.param_list)}

        weights_path = folder_path / "weights.npz"
        np.savez(weights_path, **param_dict)

        # ---------- Save model architecture ----------
        json_dict = self.to_dict()

        json_path = folder_path / "model_data.json"
        with open(json_path, "w", encoding="utf-8") as file:
            json.dump(json_dict, file, indent=4, ensure_ascii=False)

        return {"model_path": json_path, "weights_path": weights_path}

    def save_execution(self, vendor=None, base_path: Path = Path("data_execution")):

        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S_%f")

        path_save = Path(base_path) / "qml" / "quantum_sequential_model" / timestamp

        path_save.mkdir(parents=True, exist_ok=True)

        # ---------- Save model ----------
        model_paths = self.to_json(folder_path=path_save)

        # ---------- Save vendor ----------
        vendor_path = None
        if vendor is not None:
            try:
                vendor_path = vendor.to_json(path_save)
            except Exception as e:
                print(f"[WARNING] Vendor serialization failed: {e}")

        # ---------- Save execution metadata ----------
        execution_metadata = {
            "timestamp": timestamp,
            "model_folder": str(path_save),
            "shots": self._shots,
            "loss_name": self.loss_name,
            "n_qubits": self.n_qubits,
            "vendor_saved": vendor is not None,
        }

        with open(path_save / "execution_info.json", "w") as f:
            json.dump(execution_metadata, f, indent=4)

        return {"execution_path": path_save, "model": model_paths, "vendor": vendor_path}
