from __future__ import annotations

import numpy as np
import pennylane as qml
from pennylane import numpy as qml_np

from sequential_model.layers.variational_layer.variational_layer import VariationalLayer


class DenseVariationalLayer(VariationalLayer):
    """RX/RY/RZ per qubit + ring entanglement."""

    def get_initial_params(self) -> qml_np.ndarray:
        return self._rand_params(shape=(self.n_qubits, 3), scale=2.0 * np.pi)

    def circuit(self, params: qml_np.ndarray):
        for wire in range(self.n_qubits):
            qml.RX(params[wire, 0], wires=wire)
            qml.RY(params[wire, 1], wires=wire)
            qml.RZ(params[wire, 2], wires=wire)

        if self.n_qubits >= 2:
            for wire in range(self.n_qubits - 1):
                qml.CNOT(wires=[wire, wire + 1])
            qml.CNOT(wires=[self.n_qubits - 1, 0])

    @property
    def layer_name(self) -> str:
        return "dense_variational_layer"
