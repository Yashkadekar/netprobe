import uuid
from sqlalchemy.ext.asyncio import AsyncSession

from app.schemas.wireless import MasterWirelessReport
from app.services.wireless_discovery_service import wireless_discovery_service
from app.services.wireless_client_service import wireless_client_service
from app.services.authentication_analysis_service import authentication_analysis_service
from app.services.behavior_analytics_service import behavior_analytics_service
from app.services.wireless_risk_assessment_service import wireless_risk_assessment_service
from app.models.scan_job import ScanJob
from app.core.logging import logger

class WirelessOrchestratorService:
    async def run_wireless_pipeline(self, target: str, db: AsyncSession, job_id: str = None) -> MasterWirelessReport:
        if not job_id:
            job_id = f"WIFI-{uuid.uuid4().hex[:12].upper()}"

        logger.info(f"Orchestrating Wireless Infrastructure Audit Job {job_id} for Target Scope: {target}")

        infra = await wireless_discovery_service.discover_infrastructure(target)
        clients = await wireless_client_service.get_wireless_client_inventory(target)
        auth_eval = await authentication_analysis_service.analyze_authentication_architecture()
        access_eval = await authentication_analysis_service.analyze_access_control_mechanisms()
        behavior_eval = await behavior_analytics_service.analyze_wireless_behavior()
        risk_eval = wireless_risk_assessment_service.calculate_wireless_risk(
            has_open_networks=auth_eval.open_networks_count > 0,
            mac_filtering_used=auth_eval.mac_filtering_observed
        )

        report = MasterWirelessReport(
            job_id=job_id,
            target_scope=target,
            total_access_points=len(infra["access_points"]),
            total_connected_clients=len(clients),
            wireless_networks=infra["networks"],
            access_points=infra["access_points"],
            controllers=infra["controllers"],
            client_inventory=clients,
            authentication_assessment=auth_eval,
            access_control_analysis=access_eval,
            ai_behavior_analysis=behavior_eval,
            composite_risk_score=risk_eval["composite_risk_score"],
            wireless_posture_grade=risk_eval["wireless_posture_grade"],
            prioritized_remediation_actions=risk_eval["remediation_actions"]
        )

        try:
            scan_job = ScanJob(
                job_id=job_id,
                target=target,
                target_type="WIRELESS_INFRASTRUCTURE",
                status="COMPLETED",
                discovered_hosts_count=len(clients),
                discovered_services_count=len(infra["access_points"]),
                full_report_json=report.model_dump()
            )
            db.add(scan_job)
            await db.flush()
        except Exception as e:
            logger.error(f"Failed to persist Wireless ScanJob record: {e}")

        return report

wireless_orchestrator = WirelessOrchestratorService()
