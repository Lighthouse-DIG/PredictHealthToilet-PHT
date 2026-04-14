from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Optional

import numpy as np
from pennylane import numpy as qml_np


class BaseLayer(ABC):
    """
    Base class for layers in QuantumSequentialModel.

    Each layer:
    - is initialized with n_qubits
    - declares whether it needs input x at circuit time
    - returns initial params (qml.numpy, requires_grad=True)
    """

    def __init__(self):
        self._n_qubits: Optional[int] = None
        self._rng: np.random.Generator = np.random.default_rng()

    def set_rng(self, rng: np.random.Generator) -> None:
        """Inject a numpy Generator to make initialization reproducible."""
        self._rng = rng

    @property
    def n_qubits(self) -> int:
        if self._n_qubits is None:
            raise ValueError("Layer not initialized. Call initialize(n_qubits=...) first.")
        return self._n_qubits

    @property
    @abstractmethod
    def is_input_needed(self) -> bool: ...

    def initialize(self, n_qubits: int) -> None:
        n = int(n_qubits)
        if n <= 0:
            raise ValueError(f"n_qubits must be >= 1, got {n_qubits!r}")
        self._n_qubits = n

    @abstractmethod
    def circuit(self, *args, **kwargs):
        """
        Apply the layer gates.
        - If is_input_needed: circuit(x, params)
        - Else:              circuit(params)
        """
        ...

    @abstractmethod
    def get_initial_params(self) -> qml_np.ndarray:
        """Return initial params as qml.numpy with requires_grad=True."""
        ...

    def _rand_params(self, shape, scale: float = np.pi) -> qml_np.ndarray:
        """Helper: random params in [0, scale)."""
        arr = self._rng.random(size=shape) * float(scale)
        return qml_np.array(arr, requires_grad=True)

    @property
    @abstractmethod
    def layer_type(self) -> str: ...

    @property
    @abstractmethod
    def layer_name(self) -> str: ...

    def to_dict(self) -> dict:
        return {"layer_type": self.layer_type, "layer_name": self.layer_name}
