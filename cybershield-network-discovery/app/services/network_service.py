from app.schemas.network import NetworkEnumeration
from app.core.redis import cache_manager

class NetworkEnumerationService:
    async def enumerate_network(self, target: str, target_type: str) -> NetworkEnumeration:
        cache_key = f"net_enum:{target}"
        cached = await cache_manager.get(cache_key)
        if cached:
            return NetworkEnumeration(**cached)

        if target_type == "ASN":
            asn_num = int(target[2:])
            prefixes = [f"192.168.1.0/24"]
            res = NetworkEnumeration(
                target=target,
                asn_number=asn_num,
                network_name=f"AS{asn_num}",
                organization=f"BGP Autonomous System {asn_num}",
                advertised_prefixes=prefixes,
                cidr_blocks=prefixes,
                ipv4_networks=prefixes,
                ipv6_networks=[],
                total_prefixes=len(prefixes),
                network_summary=f"Autonomous system AS{asn_num} network scope."
            )
        elif target_type == "CIDR":
            res = NetworkEnumeration(
                target=target,
                asn_number=None,
                network_name="Internal Subnet Scope",
                organization="Private Subnet Target",
                advertised_prefixes=[target],
                cidr_blocks=[target],
                ipv4_networks=[target] if "." in target else [],
                ipv6_networks=[target] if ":" in target else [],
                total_prefixes=1,
                network_summary=f"Target network range {target} configured for asset discovery."
            )
        else: # Single IP
            base_cidr = f"{target.rsplit('.', 1)[0]}.0/24" if "." in target else f"{target}/128"
            res = NetworkEnumeration(
                target=target,
                asn_number=None,
                network_name="Single Host Target",
                organization="Host Target Scope",
                advertised_prefixes=[base_cidr],
                cidr_blocks=[base_cidr],
                ipv4_networks=[base_cidr] if "." in target else [],
                ipv6_networks=[base_cidr] if ":" in target else [],
                total_prefixes=1,
                network_summary=f"Single host target {target} mapped to enclosing network segment {base_cidr}."
            )

        await cache_manager.set(cache_key, res.model_dump())
        return res

network_service = NetworkEnumerationService()
