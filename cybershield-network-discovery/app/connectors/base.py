from abc import ABC, abstractmethod
from typing import Any, Dict

class BaseConnector(ABC):
    """
    Abstract Base Class for Network Discovery & Protocol Probing Connectors.
    Decouples raw socket/network protocols from core business logic services.
    """
    @abstractmethod
    async def execute_probe(self, target: str, **kwargs) -> Dict[str, Any]:
        pass
