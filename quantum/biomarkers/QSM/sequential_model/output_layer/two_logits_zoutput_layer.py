from __future__ import annotations

from typing import Any, Dict, Iterable

import pennylane as qml

from sequential_model.output_layer.output_layer import OutputLayer


class TwoLogitsZOutputLayer(OutputLayer):
    """
    Output layer que devuelve 2 logits (C=2) como expvals en Z
    para cumplir con cross_entropy de tu modelo:
      pred.shape == (N, 2)
    """

    def __init__(self, wires: Iterable[int]):
        self.wires = [int(w) for w in wires]
        if len(self.wires) != 2:
            raise ValueError("TwoLogitsZOutputLayer requiere exactamente 2 wires.")

    @property
    def layer_name(self) -> str:
        return "two_logits_zoutput_layer"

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
        return raw_output

    @staticmethod
    def build_from_json_params(json_params) -> "TwoLogitsZOutputLayer":
        return TwoLogitsZOutputLayer(wire=json_params["wires"])
