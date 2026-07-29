from fastapi import APIRouter, Response
from app.services.network_service import network_service
from app.services.subnet_service import subnet_service
from app.services.host_service import host_service
from app.services.device_service import device_service
from app.services.topology_service import topology_service

router = APIRouter()

@router.get("/mermaid", response_class=Response)
async def export_topology_mermaid(target: str = "192.168.1.0/24"):
    """
    GET /api/v1/topology/mermaid
    Exports network topology as a Mermaid.js diagram string.
    """
    net_enum = await network_service.enumerate_network(target, "CIDR" if "/" in target else "IPv4")
    subnets = await subnet_service.discover_subnets(net_enum.cidr_blocks)
    hosts = await host_service.discover_hosts(target, "CIDR" if "/" in target else "IPv4")
    devices = await device_service.identify_devices(hosts)
    mermaid_str = topology_service.generate_mermaid_diagram(target, subnets, devices)
    
    return Response(
        content=mermaid_str,
        media_type="text/plain",
        headers={"Content-Disposition": "inline; filename=topology.mermaid"}
    )

@router.get("/graphml", response_class=Response)
async def export_topology_graphml(target: str = "192.168.1.0/24"):
    """
    GET /api/v1/topology/graphml
    Exports network topology as GraphML XML for visualization in yEd or Gephi.
    """
    net_enum = await network_service.enumerate_network(target, "CIDR" if "/" in target else "IPv4")
    subnets = await subnet_service.discover_subnets(net_enum.cidr_blocks)
    hosts = await host_service.discover_hosts(target, "CIDR" if "/" in target else "IPv4")
    devices = await device_service.identify_devices(hosts)
    graphml_str = topology_service.generate_graphml_xml(target, subnets, devices)

    return Response(
        content=graphml_str,
        media_type="application/xml",
        headers={"Content-Disposition": "attachment; filename=topology.graphml"}
    )
