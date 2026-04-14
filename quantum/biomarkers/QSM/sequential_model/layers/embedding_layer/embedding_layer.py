from __future__ import annotations

from abc import abstractmethod
from typing import Optional

import numpy as np
from pennylane import numpy as qml_np

from sequential_model.layers.base_layer import BaseLayer


class EmbeddingLayer(BaseLayer):
    @property
    def is_input_needed(self) -> bool:
        return True

    @property
    def layer_type(self) -> str:
        return "embedding_layer"

    @abstractmethod
    def circuit(self, x: np.ndarray, params: Optional[qml_np.ndarray] = None): ...
