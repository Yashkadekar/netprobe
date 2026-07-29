from typing import Dict, Any, List
from app.graph.graph_engine import graph_engine
from app.graph.mermaid_exporter import mermaid_exporter
from app.graph.graphml_exporter import graphml_exporter

class TopologyInferenceService:
    async def infer_topology(self, target: str, inventory: List[Dict[str, Any]]) -> Dict[str, Any]:
        subnets = [{"cidr": f"{target}/24" if "/" not in target else target, "subnet_classification": "Internal DMZ"}]
        devs = [{"ip_address": item.get("ip_address", "192.168.1.1"), "device_type": item.get("device_type", "Host"), "vendor": item.get("vendor", "Generic")} for item in inventory]

        graph = graph_engine.build_topology_graph(target, subnets, devs)
        mermaid_str = mermaid_exporter.export_mermaid(graph)
        graphml_xml = graphml_exporter.export_graphml(graph)

        return {
            "graph": graph,
            "mermaid_diagram": mermaid_str,
            "graphml_xml": graphml_xml,
            "connectivity_matrix": [
                {"source_subnet": subnets[0]["cidr"], "target_subnet": "10.0.0.0/16", "status": "FILTERED_BY_FIREWALL"}
            ]
        }

topology_inference_service = TopologyInferenceService()
