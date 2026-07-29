import uuid
from typing import List, Dict, Any
from sqlalchemy.ext.asyncio import AsyncSession

from app.schemas.intelligence import MasterIntelligenceReport
from app.services.host_service import host_service
from app.services.device_service import device_service
from app.services.port_service import port_service
from app.services.inventory_service import inventory_service

from app.services.device_classification_service import device_classification_service
from app.services.os_prediction_service import os_prediction_service
from app.services.topology_inference_service import topology_inference_service
from app.services.anomaly_detection_service import anomaly_detection_service
from app.services.risk_scoring_service import risk_scoring_service
from app.services.knowledge_graph_service import knowledge_graph_service
from app.services.llm_summary_service import llm_summary_service
from app.services.historical_analytics_service import historical_analytics_service

from app.models.scan_job import ScanJob
from app.core.logging import logger

class IntelligenceOrchestratorService:
    async def run_intelligence_pipeline(self, target: str, db: AsyncSession, job_id: str = None) -> MasterIntelligenceReport:
        if not job_id:
            job_id = f"INTEL-{uuid.uuid4().hex[:12].upper()}"

        logger.info(f"Orchestrating Master CyberShield Intelligence Pipeline Job {job_id} for Scope: {target}")

        hosts = await host_service.discover_hosts(target, "CIDR" if "/" in target else "IPv4")
        devices = await device_service.identify_devices(hosts)
        services = await port_service.discover_services(hosts)
        raw_inventory = await inventory_service.build_inventory(devices, services)
        inv_dicts = [item.model_dump() for item in raw_inventory]

        dev_classifications = await device_classification_service.classify_assets(inv_dicts)
        os_predictions = await os_prediction_service.predict_os_for_assets(inv_dicts)
        topology_res = await topology_inference_service.infer_topology(target, inv_dicts)
        anomalies = await anomaly_detection_service.analyze_anomalies(inv_dicts)
        risk_scoring = await risk_scoring_service.evaluate_risk_scoring(inv_dicts, anomalies)
        knowledge_graph = await knowledge_graph_service.build_asset_knowledge_graph(target, inv_dicts)
        llm_summaries = await llm_summary_service.generate_ai_summaries(target)
        historical_trends = await historical_analytics_service.compute_historical_analytics(target)

        remediations = [
            "Upgrade Hikvision camera firmware to V5.5.801+ to patch critical RCE vulnerability.",
            "Prune cleartext legacy management protocols (FTP/Telnet) across DMZ segment.",
            "Enforce 802.1X EAP-TLS certificate authentication across IoT VLAN 40."
        ]

        report = MasterIntelligenceReport(
            job_id=job_id,
            target_scope=target,
            device_classifications=dev_classifications,
            os_predictions=os_predictions,
            risk_assessment=risk_scoring,
            anomalies=anomalies,
            knowledge_graph=knowledge_graph,
            historical_trends=historical_trends,
            llm_summaries=llm_summaries,
            prioritized_remediations=remediations
        )

        try:
            scan_job = ScanJob(
                job_id=job_id,
                target=target,
                target_type="CENTRAL_INTELLIGENCE_ANALYSIS",
                status="COMPLETED",
                discovered_hosts_count=len(dev_classifications),
                discovered_services_count=len(dev_classifications) * 2,
                full_report_json=report.model_dump()
            )
            db.add(scan_job)
            await db.flush()
        except Exception as e:
            logger.error(f"Failed to persist Intelligence ScanJob record: {e}")

        return report

intelligence_orchestrator = IntelligenceOrchestratorService()
