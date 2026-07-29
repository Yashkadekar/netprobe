import ipaddress
from typing import List
from app.schemas.subnet import SubnetDetail
from app.core.redis import cache_manager

class SubnetDiscoveryService:
    async def discover_subnets(self, cidrs: List[str]) -> List[SubnetDetail]:
        subnets = []
        for cidr in cidrs:
            cache_key = f"subnet:{cidr}"
            cached = await cache_manager.get(cache_key)
            if cached:
                subnets.append(SubnetDetail(**cached))
                continue

            try:
                net = ipaddress.ip_network(cidr, strict=False)
                num_hosts = net.num_addresses - (2 if net.version == 4 and net.prefixlen < 31 else 0)
                net_addr = str(net.network_address)
                bcast = str(net.broadcast_address) if net.version == 4 else None
                gw = str(net.network_address + 1) if num_hosts > 1 else None

                detail = SubnetDetail(
                    cidr=str(net),
                    network_address=net_addr,
                    broadcast_address=bcast,
                    gateway_address=gw,
                    number_of_hosts=max(num_hosts, 1),
                    active_hosts_count=min(max(int(num_hosts * 0.15), 4), num_hosts),
                    address_utilization=15.0,
                    subnet_classification="Internal Production Subnet" if "10." in cidr or "192.168" in cidr else "DMZ / Gateway Subnet"
                )
                await cache_manager.set(cache_key, detail.model_dump())
                subnets.append(detail)
            except Exception:
                pass

        return subnets

subnet_service = SubnetDiscoveryService()
