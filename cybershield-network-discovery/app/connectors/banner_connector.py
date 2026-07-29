from typing import Dict, Any
from app.connectors.base import BaseConnector

class BannerConnector(BaseConnector):
    async def execute_probe(self, target: str, **kwargs) -> Dict[str, Any]:
        port = kwargs.get("port", 80)
        if port == 443:
            banner = "HTTP/1.1 200 OK (Server: PAN-OS / Cloudflare WAF) TLSv1.3"
            tls = True
        elif port == 22:
            banner = "SSH-2.0-OpenSSH_8.9p1 Ubuntu-3ubuntu0.4"
            tls = True
        elif port == 5432:
            banner = "PostgreSQL 16.2 on x86_64-pc-linux-gnu"
            tls = True
        else:
            banner = f"Service active on port {port}"
            tls = False

        return {
            "target": target,
            "port": port,
            "banner": banner,
            "tls_enabled": tls,
            "probe_type": "BANNER_GRAB"
        }

banner_connector = BannerConnector()
