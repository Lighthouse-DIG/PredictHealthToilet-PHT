from __future__ import annotations

from typing import Any, Dict, Iterable, List

import pennylane as qml

from sequential_model.output_layer.output_layer import OutputLayer


class MultiExpvalZOutputLayer(OutputLayer):
    """Measures the expectation value of PauliZ on multiple wires."""

    def __init__(self, wires: Iterable[int]):
        self.wires: List[int] = [int(w) for w in wires]

    @property
    def layer_name(self) -> str:
        return "multi_expval_zoutput_layer"

    def to_dict(self) -> Dict[str, Any]:
        return {"layer_name": self.layer_name, "data": {"wires": self.wires}}

    def circuit(self):
        return [qml.expval(qml.PauliZ(w)) for w in self.wires]

    def interpret_output(self, raw_output):
        """
        Return a consistent 1D tensor/array-like without breaking autodiff.
        """
        # Often QNode returns list/tuple already; stack to a vector
        if isinstance(raw_output, (list, tuple)):
            return qml.math.stack(raw_output)

        # If it's already an array/tensor, keep it
        return raw_output

    @staticmethod
    def build_from_json_params(json_params) -> "MultiExpvalZOutputLayer":
        return MultiExpvalZOutputLayer(wires=json_params["wires"])
