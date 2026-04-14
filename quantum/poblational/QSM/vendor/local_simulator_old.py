from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, Optional, Tuple

import pennylane as qml


class LocalSimulator:
    """
    Vendor local basado en PennyLane default.qubit.

    Encapsula la creación del device y la ejecución de circuitos.
    Compatible con el patrón esperado por QuantumSequentialModel:
        vendor.run_circuit(circuit, qubits=..., shots=..., params={...})
    """

    def __init__(self, device_name: str = "default.qubit") -> None:
        self.device_name = device_name
        self._qnode_cache: Dict[Tuple[int, Optional[int], int], qml.QNode] = {}

    def _build_qnode(self, circuit, qubits: int, shots: Optional[int]):
        dev = qml.device(
            self.device_name,
            wires=int(qubits),
            shots=shots,
        )
        return qml.QNode(circuit, dev)

    def _get_qnode(self, circuit, qubits: int, shots: Optional[int]):
        key = (int(qubits), shots, id(circuit))

        if key not in self._qnode_cache:
            self._qnode_cache[key] = self._build_qnode(
                circuit=circuit,
                qubits=qubits,
                shots=shots,
            )

        return self._qnode_cache[key]

    def run_circuit(
        self,
        circuit,
        qubits: int,
        shots: Optional[int],
        params: Optional[dict[str, Any]] = None,
    ):
        """
        Ejecuta un circuito PennyLane sobre default.qubit.

        Parameters
        ----------
        circuit:
            Función de circuito con firma compatible, por ejemplo:
            circuit(param_list=..., x=...)
        qubits:
            Número de wires.
        shots:
            Número de shots. Si es None, ejecución analítica.
        params:
            Diccionario de parámetros que se pasa como kwargs al circuito.
        """
        qnode = self._get_qnode(circuit=circuit, qubits=qubits, shots=shots)
        params = params or {}
        return qnode(**params)

    def clear_cache(self) -> None:
        """Limpia la caché interna de QNodes."""
        self._qnode_cache.clear()

    def to_dict(self) -> dict:
        return {
            "vendor_type": self.__class__.__name__,
            "device_name": self.device_name,
        }

    def to_json(self, folder_path: Path | str):
        folder_path = Path(folder_path)
        folder_path.mkdir(parents=True, exist_ok=True)

        vendor_path = folder_path / "vendor.json"
        with open(vendor_path, "w", encoding="utf-8") as f:
            json.dump(self.to_dict(), f, indent=4, ensure_ascii=False)

        return vendor_path