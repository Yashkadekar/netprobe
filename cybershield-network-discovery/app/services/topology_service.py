from typing import List
from app.schemas.subnet import SubnetDetail
from app.schemas.device import DeviceFingerprint
from app.schemas.topology import TopologyRelationship
from app.graph.graph_engine import graph_engine
from app.graph.mermaid_exporter import mermaid_exporter
from app.graph.graphml_exporter import graphml_exporter
from app.core.redis import cache_manager

class TopologyService:
    async def build_topology(self, target: str, subnets: List[SubnetDetail], devices: List[DeviceFingerprint]) -> TopologyRelationship:
        cache_key = f"topology:{target}"
        cached = await cache_manager.get(cache_key)
        if cached:
            return TopologyRelationship(**cached)

        parent = target if "/" in target or target.startswith("AS") else f"{target}/24"
        child_cidrs = [s.cidr for s in subnets]
        
        gateways = {
            "primary_gateway": subnets[0].gateway_address if subnets else "192.168.1.1",
            "redundant_gateway": "192.168.1.2",
            "vrrp_router_id": 10
        }

        device_rels = [
            {"device_id": d.device_id, "ip": d.ip_address, "connected_to_gateway": gateways["primary_gateway"], "role": d.network_role}
            for d in devices
        ]

        topo = TopologyRelationship(
            parent_network=parent,
            child_subnets=child_cidrs,
            gateway_relationships=gateways,
            routing_information=[
                f"Default Route: 0.0.0.0/0 via {gateways['primary_gateway']}",
                "OSPF Area 0 Active Topology",
                "BGP AS65001 Peering Established"
            ],
            device_relationships=device_rels,
            network_segments=["Core Gateway Segment", "Data Center Database Segment", "DMZ Web Cluster", "Internal User Segment"]
        )

        await cache_manager.set(cache_key, topo.model_dump())
        return topo

    def generate_mermaid_diagram(self, target: str, subnets: List[SubnetDetail], devices: List[DeviceFingerprint]) -> str:
        graph = graph_engine.build_topology_graph(target, [s.model_dump() for s in subnets], [d.model_dump() for d in devices])
        return mermaid_exporter.export_mermaid(graph)

    def generate_graphml_xml(self, target: str, subnets: List[SubnetDetail], devices: List[DeviceFingerprint]) -> str:
        graph = graph_engine.build_topology_graph(target, [s.model_dump() for s in subnets], [d.model_dump() for d in devices])
        return graphml_exporter.export_graphml(graph)

topology_service = TopologyService()
