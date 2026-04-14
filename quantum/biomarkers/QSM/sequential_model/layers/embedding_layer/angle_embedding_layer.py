from __future__ import annotations

from typing import Optional

import numpy as np
import pennylane as qml
from pennylane import numpy as qml_np

from sequential_model.layers.embedding_layer.embedding_layer import EmbeddingLayer


class AngleEmbeddingLayer(EmbeddingLayer):
    """Encodes a classical feature vector into single-qubit rotations."""

    def __init__(self, rotation: str = "RY"):
        super().__init__()
        rot = rotation.upper().strip()
        if rot not in {"RX", "RY", "RZ"}:
            raise ValueError("rotation must be one of: RX, RY, RZ")
        self.rotation = rot

    def get_initial_params(self) -> qml_np.ndarray:
        return qml_np.array([], requires_grad=True)

    def circuit(self, x: np.ndarray, params: Optional[qml_np.ndarray] = None):
        x = np.asarray(x)
        if x.shape[0] < self.n_qubits:
            raise ValueError(f"Input x must have at least n_qubits={self.n_qubits} features; got shape {x.shape}.")

        for wire in range(self.n_qubits):
            angle = x[wire]
            if self.rotation == "RX":
                qml.RX(angle, wires=wire)
            elif self.rotation == "RY":
                qml.RY(angle, wires=wire)
            else:
                qml.RZ(angle, wires=wire)

    @property
    def layer_name(self) -> str:
        return "angle_embedding_layer"
