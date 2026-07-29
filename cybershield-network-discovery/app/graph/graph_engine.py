from typing import List, Dict, Any

class NetworkGraphEngine:
    def build_topology_graph(self, target: str, subnets: List[Dict[str, Any]], devices: List[Dict[str, Any]]) -> Dict[str, Any]:
        nodes = [{"id": target, "label": f"Root Target ({target})", "type": "root"}]
        edges = []

        for sub in subnets:
            sub_id = sub.get("cidr", "192.168.1.0/24")
            nodes.append({"id": sub_id, "label": f"Subnet {sub_id}", "type": "subnet", "classification": sub.get("subnet_classification")})
            edges.append({"source": target, "target": sub_id, "relationship": "contains"})

        for dev in devices:
            dev_id = dev.get("device_id", dev.get("ip_address"))
            ip = dev.get("ip_address")
            nodes.append({
                "id": dev_id,
                "label": f"{dev.get('device_type')} ({ip})",
                "type": "device",
                "os": dev.get("operating_system"),
                "vendor": dev.get("vendor")
            })
            # Connect device to first subnet
            if subnets:
                edges.append({"source": subnets[0].get("cidr"), "target": dev_id, "relationship": "member_of"})

        return {"nodes": nodes, "edges": edges}

graph_engine = NetworkGraphEngine()
