from __future__ import annotations

from typing import Any, Dict

import numpy as np
import pennylane as qml

from sequential_model.output_layer.output_layer import OutputLayer


class ExpvalZOutputLayer(OutputLayer):
    """Measures the expectation value of PauliZ on a given wire."""

    def __init__(self, wire: int = 0):
        self.wire = int(wire)

    @property
    def layer_name(self) -> str:
        return "expval_zoutput_layer"

    def to_dict(self) -> Dict[str, Any]:
        return {"layer_name": self.layer_name, "data": {"wire": self.wire}}

    def circuit(self):
        return qml.expval(qml.PauliZ(self.wire))

    def interpret_output(self, raw_output):
        """
        Normalize vendor output WITHOUT breaking autodiff.

        - Don't cast to float.
        - Keep PennyLane/autograd-compatible values.
        """
        if isinstance(raw_output, (list, tuple)) and len(raw_output) == 1:
            return raw_output[0]

        if isinstance(raw_output, np.ndarray) and raw_output.size == 1:
            return raw_output.reshape(-1)[0]

        return raw_output

    @staticmethod
    def build_from_json_params(json_params) -> "ExpvalZOutputLayer":
        return ExpvalZOutputLayer(wire=json_params["wire"])
