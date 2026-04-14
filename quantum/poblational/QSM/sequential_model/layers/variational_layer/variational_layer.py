from __future__ import annotations

from abc import abstractmethod

from pennylane import numpy as qml_np

from sequential_model.layers.base_layer import BaseLayer


class VariationalLayer(BaseLayer):
    """Capa variacional (no necesita x)."""

    @property
    def is_input_needed(self) -> bool:
        return False

    @property
    def layer_type(self) -> str:
        return "variational_layer"

    @abstractmethod
    def circuit(self, params: qml_np.ndarray): ...

    @abstractmethod
    def get_initial_params(self) -> qml_np.ndarray: ...
