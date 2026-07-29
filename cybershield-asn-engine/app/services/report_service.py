import uuid
from typing import Tuple
from sqlalchemy.ext.asyncio import AsyncSession

from app.schemas.report import MasterIntelligenceReport
from app.services.ip_validation_service import ip_validation_service
from app.services.asn_service import asn_service
from app.services.bgp_service import bgp_service
from app.services.isp_service import isp_service
from app.services.peering_service import peering_service
from app.services.multi_asn_service import multi_asn_service
from app.services.whois_service import whois_service
from app.services.dns_service import dns_service
from app.services.ai_service import ai_service
from app.models.investigation import Investigation
from app.core.logging import logger

class ReportOrchestratorService:
    async def generate_full_report(self, ip_address: str, db: AsyncSession, job_id: str = None) -> MasterIntelligenceReport:
        if not job_id:
            job_id = f"INV-{uuid.uuid4().hex[:12].upper()}"

        clean_ip, ip_ver = ip_validation_service.validate_and_parse(ip_address)
        logger.info(f"Orchestrating investigation {job_id} for IP: {clean_ip} (v{ip_ver})")

        # 1. Module 1: ASN Resolution
        asn_res = await asn_service.resolve_asn(clean_ip)

        # 2. Modules 2 & 7: BGP Prefix Enumeration & Intelligence
        prefix_enum, bgp_intel = await bgp_service.get_bgp_intelligence(clean_ip, asn_res.asn_number)

        # 3. Module 3: ISP Profile
        isp_prof = await isp_service.get_isp_profile(asn_res.organization, asn_res.asn_number)

        # 4. Module 4: Peering Intelligence
        peer_intel = await peering_service.get_peering_intelligence(asn_res.asn_number)

        # 5. Module 5: Multi-ASN Detection
        multi_asn = await multi_asn_service.detect_multi_asn(asn_res.organization, asn_res.asn_number)

        # 6. Module 6: WHOIS Intelligence
        whois_intel = await whois_service.get_whois_intelligence(clean_ip, asn_res.organization)

        # 7. Module 8: DNS Intelligence
        dns_intel = await dns_service.resolve_dns_intelligence(clean_ip)

        # 8. Module 9: AI Risk Analysis
        ai_risk = await ai_service.evaluate_risk(clean_ip, asn_res.asn_number, isp_prof.isp_name)

        report = MasterIntelligenceReport(
            job_id=job_id,
            input_ip=clean_ip,
            ip_version=ip_ver,
            asn_details=asn_res,
            prefix_enumeration=prefix_enum,
            isp_profile=isp_prof,
            peering_intelligence=peer_intel,
            multi_asn_detection=multi_asn,
            whois_intelligence=whois_intel,
            bgp_intelligence=bgp_intel,
            dns_intelligence=dns_intel,
            ai_risk_analysis=ai_risk
        )

        # Save or update Investigation in DB
        try:
            inv_record = Investigation(
                job_id=job_id,
                ip_address=clean_ip,
                ip_version=ip_ver,
                status="COMPLETED",
                asn_number=asn_res.asn_number,
                isp_name=isp_prof.isp_name,
                risk_score=ai_risk.isp_risk_score,
                threat_level="High" if ai_risk.isp_risk_score > 60 else ("Medium" if ai_risk.isp_risk_score > 30 else "Low"),
                full_report_json=report.model_dump()
            )
            db.add(inv_record)
            await db.flush()
        except Exception as e:
            logger.error(f"Failed to persist investigation record to DB: {e}")

        return report

report_orchestrator = ReportOrchestratorService()
