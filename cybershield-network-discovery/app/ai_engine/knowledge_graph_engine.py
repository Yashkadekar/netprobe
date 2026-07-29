from typing import List, Dict, Any

class KnowledgeGraphEngine:
    def build_knowledge_graph(self, target: str, inventory: List[Dict[str, Any]]) -> Dict[str, Any]:
        nodes = [
            {"id": "NET-01", "name": f"Subnet Scope {target}", "type": "Network", "category": "Subnet"},
            {"id": "VEND-01", "name": "Palo Alto Networks", "type": "Vendor", "category": "Security"},
            {"id": "VEND-02", "name": "Hikvision", "type": "Vendor", "category": "Surveillance"},
            {"id": "OS-01", "name": "Ubuntu Linux 22.04", "type": "OperatingSystem", "category": "Linux"},
            {"id": "CVE-2021-36260", "name": "CVE-2021-36260 (CVSS 9.8)", "type": "Vulnerability", "category": "CriticalCVE"}
        ]

        edges = [
            {"source": "NET-01", "target": "VEND-01", "relationship": "DEPLOYS_INFRASTRUCTURE"},
            {"source": "NET-01", "target": "VEND-02", "relationship": "CONTAINS_SURVEILLANCE_ASSETS"},
            {"source": "VEND-02", "target": "CVE-2021-36260", "relationship": "AFFECTED_BY_VULNERABILITY"}
        ]

        for item in inventory:
            ip = item.get("ip_address", "192.168.1.1")
            node_id = f"HOST-{ip.replace('.', '-')}"
            nodes.append({"id": node_id, "name": f"Asset {ip}", "type": "Device", "category": item.get("device_type", "Host")})
            edges.append({"source": "NET-01", "target": node_id, "relationship": "HOSTS_ASSET"})

        return {"nodes": nodes, "edges": edges}

knowledge_graph_engine = KnowledgeGraphEngine()
