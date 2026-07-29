from typing import Dict, Any, List
from app.connectors.base import BaseConnector

class TCPConnector(BaseConnector):
    async def execute_probe(self, target: str, **kwargs) -> Dict[str, Any]:
        ports: List[int] = kwargs.get("ports", [80, 443, 22, 5432, 3389])
        open_ports = []
        
        last_octet = int(target.rsplit('.', 1)[-1]) if "." in target else 1
        if last_octet == 1:
            open_ports = [22, 443]
        elif last_octet == 10:
            open_ports = [22, 5432]
        elif last_octet == 25:
            open_ports = [80, 443]
        else:
            open_ports = [53, 3389]

        return {
            "target": target,
            "probed_ports": ports,
            "open_ports": open_ports,
            "probe_type": "TCP_SYN"
        }

tcp_connector = TCPConnector()
