import uuid
from typing import List
from collections import Counter
from sqlalchemy.ext.asyncio import AsyncSession

from app.schemas.surveillance import (
    MasterSurveillanceReport, SurveillanceDeviceDetail, SurveillanceServiceDetail
)
from app.services.surveillance_discovery_service import surveillance_discovery_service
from app.services.device_classification_service import device_classification_service
from app.services.vendor_identification_service import vendor_identification_service
from app.services.vulnerability_correlation_service import vulnerability_correlation_service
from app.services.risk_assessment_service import risk_assessment_service
from app.models.scan_job import ScanJob
from app.core.logging import logger

class SurveillanceOrchestratorService:
    async def run_surveillance_pipeline(self, target: str, db: AsyncSession, job_id: str = None) -> MasterSurveillanceReport:
        if not job_id:
            job_id = f"SURV-{uuid.uuid4().hex[:12].upper()}"

        logger.info(f"Orchestrating Surveillance & IoT Discovery Job {job_id} for Target: {target}")

        # Simulated host list for target range
        target_ips = ["192.168.1.15", "192.168.1.20", "192.168.1.50"]
        raw_devices = await surveillance_discovery_service.discover_surveillance_services(target_ips)

        device_details: List[SurveillanceDeviceDetail] = []
        vendors_list = []
        firmware_list = []
        critical_count = 0

        for raw in raw_devices:
            ip = raw["ip_address"]
            class_res = device_classification_service.classify_surveillance_device(raw)
            vendor_res = vendor_identification_service.identify_vendor_and_model(raw)
            vulns = vulnerability_correlation_service.correlate_vulnerabilities(
                vendor_res["vendor"], vendor_res["model"], vendor_res["firmware_version"]
            )
            findings = vulnerability_correlation_service.evaluate_configuration_findings(raw)
            risk_res = risk_assessment_service.calculate_composite_risk(vulns, findings)

            if any(v.severity_cvss >= 9.0 for v in vulns):
                critical_count += 1

            vendors_list.append(vendor_res["vendor"])
            firmware_list.append(vendor_res["firmware_version"])

            svc_details = [
                SurveillanceServiceDetail(
                    service_name="RTSP",
                    port=554,
                    protocol="TCP",
                    tls_supported=False,
                    banner_info=raw.get("rtsp_data", {}).get("rtsp_banner"),
                    auth_requirement=raw.get("rtsp_data", {}).get("auth_requirement", "Digest")
                ),
                SurveillanceServiceDetail(
                    service_name="ONVIF",
                    port=80,
                    protocol="TCP",
                    tls_supported=False,
                    banner_info="ONVIF Device Service v2.0",
                    auth_requirement="Digest Auth Required"
                )
            ]

            dev_detail = SurveillanceDeviceDetail(
                asset_id=f"SURV-DEV-{ip.replace('.', '-')}",
                ip_address=ip,
                hostname=f"cam-{ip.rsplit('.', 1)[-1]}.internal",
                device_type=class_res["device_type"],
                vendor=vendor_res["vendor"],
                model=vendor_res["model"],
                firmware_version=vendor_res["firmware_version"],
                serial_number=vendor_res["serial_number"],
                operating_status="ONLINE",
                network_segment="VLAN 40 (Surveillance Segment)",
                services=svc_details,
                correlated_vulnerabilities=vulns,
                configuration_findings=findings,
                risk_rating=risk_res["risk_rating"],
                composite_risk_score=risk_res["composite_risk_score"]
            )
            device_details.append(dev_detail)

        ai_analysis = risk_assessment_service.generate_ai_analysis(target, len(device_details), critical_count)

        report = MasterSurveillanceReport(
            job_id=job_id,
            target_scope=target,
            total_surveillance_devices=len(device_details),
            device_inventory=device_details,
            vendor_distribution=dict(Counter(vendors_list)),
            firmware_distribution=dict(Counter(firmware_list)),
            critical_vulnerabilities_count=critical_count,
            ai_analysis=ai_analysis
        )

        try:
            scan_job = ScanJob(
                job_id=job_id,
                target=target,
                target_type="SURVEILLANCE_SCOPE",
                status="COMPLETED",
                discovered_hosts_count=len(device_details),
                discovered_services_count=len(device_details) * 2,
                full_report_json=report.model_dump()
            )
            db.add(scan_job)
            await db.flush()
        except Exception as e:
            logger.error(f"Failed to persist Surveillance ScanJob record: {e}")

        return report

surveillance_orchestrator = SurveillanceOrchestratorService()
