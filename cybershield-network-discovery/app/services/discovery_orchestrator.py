import uuid
from sqlalchemy.ext.asyncio import AsyncSession

from app.schemas.report import MasterDiscoveryReport
from app.services.scope_validation_service import scope_validation_service
from app.services.network_service import network_service
from app.services.subnet_service import subnet_service
from app.services.host_service import host_service
from app.services.device_service import device_service
from app.services.port_service import port_service
from app.services.topology_service import topology_service
from app.services.dns_service import dns_service
from app.services.inventory_service import inventory_service
from app.services.change_service import change_service
from app.services.ai_analysis_service import ai_analysis_service

from app.services.service_inventory_service import service_inventory_service
from app.services.security_infra_service import security_infra_service
from app.services.firewall_analysis_service import firewall_analysis_service
from app.services.ids_analysis_service import ids_analysis_service
from app.services.dmz_service import dmz_service
from app.services.waf_analysis_service import waf_analysis_service
from app.services.defensive_kb_service import defensive_kb_service
from app.services.security_posture_service import security_posture_service

from app.events.event_bus import event_bus
from app.events.platform_events import AssetDiscoveredEvent, SecurityPostureChangedEvent
from app.models.scan_job import ScanJob
from app.core.logging import logger

class MasterDiscoveryOrchestratorService:
    async def run_discovery_pipeline(self, target: str, db: AsyncSession, job_id: str = None) -> MasterDiscoveryReport:
        if not job_id:
            job_id = f"SCAN-{uuid.uuid4().hex[:12].upper()}"

        clean_target, target_type = scope_validation_service.validate_target(target)
        logger.info(f"Orchestrating Network Security & Posture Discovery Job {job_id} for Target: {clean_target} ({target_type})")

        # 1. Module 1: Network Enumeration
        net_enum = await network_service.enumerate_network(clean_target, target_type)

        # 2. Module 2: Subnet Discovery
        subnets = await subnet_service.discover_subnets(net_enum.cidr_blocks)

        # 3. Module 3: Host Discovery
        hosts = await host_service.discover_hosts(clean_target, target_type)

        # 4. Module 4: Device & OS Fingerprinting
        devices = await device_service.identify_devices(hosts)

        # 5. Module 5: Service Discovery
        services = await port_service.discover_services(hosts)

        # 6. Module 6: Topology Mapping
        topology = await topology_service.build_topology(clean_target, subnets, devices)

        # 7. Module 7: DNS Intelligence
        dns_intel = await dns_service.resolve_dns(hosts)

        # 8. Module 8: Asset Inventory Aggregator
        inventory = await inventory_service.build_inventory(devices, services)

        # 9. Module 9: Change Detection
        changes = await change_service.compute_change_history(inventory)

        # 10. Module 10: AI Network Health Analysis
        ai_analysis = await ai_analysis_service.analyze_network_health(clean_target, inventory)

        # 11. Module 11: Service Inventory Summary
        service_summary = await service_inventory_service.build_service_inventory_summary(services)

        # 12. Modules 13 & 17: Security Infrastructure & WAF Catalog
        security_infra = await security_infra_service.identify_security_controls(devices)

        # 13. Module 14: Firewall Analysis
        firewall_analysis = await firewall_analysis_service.analyze_firewall_posture(services)

        # 14. Module 15: IDS / IPS Assessment
        ids_ips_assessment = await ids_analysis_service.assess_ids_ips_coverage(net_enum.cidr_blocks)

        # 15. Module 16: DMZ Architecture Analysis
        dmz_analysis = await dmz_service.analyze_dmz_architecture(clean_target)

        # 16. Module 17: WAF Identification
        waf_inventory = await waf_analysis_service.identify_waf_controls(clean_target)

        # 17. Module 18: Defensive Knowledge Base Topics
        kb_topics = await defensive_kb_service.get_all_topics()

        # 18. Module 19: AI Security Posture Assessment
        security_posture = await security_posture_service.evaluate_security_posture(clean_target, inventory)

        # Emit platform events via EventBus
        for dev in devices:
            await event_bus.publish(
                AssetDiscoveredEvent(
                    event_id=f"EVT-{uuid.uuid4().hex[:8]}",
                    device_id=dev.device_id,
                    ip_address=dev.ip_address,
                    device_type=dev.device_type,
                    operating_system=dev.operating_system
                )
            )

        await event_bus.publish(
            SecurityPostureChangedEvent(
                event_id=f"EVT-{uuid.uuid4().hex[:8]}",
                target=clean_target,
                exposure_score=security_posture.exposure_score,
                network_health=security_posture.overall_security_posture
            )
        )

        report = MasterDiscoveryReport(
            job_id=job_id,
            target=clean_target,
            network_enumeration=net_enum,
            subnets=subnets,
            hosts=hosts,
            devices=devices,
            services=services,
            topology=topology,
            dns_intelligence=dns_intel,
            inventory=inventory,
            change_history=changes,
            ai_analysis=ai_analysis,
            service_inventory_summary=service_summary,
            security_infrastructure=security_infra,
            firewall_analysis=firewall_analysis,
            ids_ips_assessment=ids_ips_assessment,
            dmz_analysis=dmz_analysis,
            waf_inventory=waf_inventory,
            security_posture_assessment=security_posture,
            defensive_knowledge_base=kb_topics
        )

        # Persist ScanJob record in PostgreSQL DB
        try:
            scan_job = ScanJob(
                job_id=job_id,
                target=clean_target,
                target_type=target_type,
                status="COMPLETED",
                discovered_hosts_count=len(hosts),
                discovered_services_count=len(services),
                full_report_json=report.model_dump()
            )
            db.add(scan_job)
            await db.flush()
        except Exception as e:
            logger.error(f"Failed to persist ScanJob record to DB: {e}")

        return report

discovery_orchestrator = MasterDiscoveryOrchestratorService()
