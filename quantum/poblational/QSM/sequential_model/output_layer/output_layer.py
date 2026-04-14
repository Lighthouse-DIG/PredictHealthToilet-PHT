from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any, Dict


class OutputLayer(ABC):
    @abstractmethod
    def circuit(self): ...

    @abstractmethod
    def interpret_output(self, raw_output: Any): ...

    @abstractmethod
    def to_dict(self) -> Dict[str, Any]: ...
