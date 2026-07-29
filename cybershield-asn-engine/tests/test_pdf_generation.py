import pytest
from app.services.pdf_service import pdf_report_generator
from app.schemas.report import MasterIntelligenceReport
from app.schemas.asn import ASNResolution
from app.schemas.bgp import IPPrefixEnumeration, BGPIntelligence, PrefixDetail
from app.schemas.isp import ISPProfile
from app.schemas.peering import PeeringIntelligence
from app.schemas.multi_asn import MultiASNDetection
from app.schemas.whois import WHOISIntelligence
from app.schemas.dns import DNSIntelligence
from app.schemas.ai_risk import AIRiskAnalysis
from app.schemas.provenance import DataProvenance

def test_pdf_rendering():
    dummy_prov = DataProvenance(source_name="Test Source", api_used="Test API", confidence_score=0.99, retrieval_method="Mock Test")
    
    report = MasterIntelligenceReport(
        job_id="INV-TEST12345",
        input_ip="8.8.8.8",
        ip_version=4,
        asn_details=ASNResolution(
            asn_number=15169,
            asn_name="AS15169-GOOGLE",
            organization="Google LLC",
            registry="ARIN",
            country="US",
            cidr="8.8.8.0/24",
            prefix="8.8.8.0/24",
            provenance=dummy_prov
        ),
        prefix_enumeration=IPPrefixEnumeration(
            announced_prefixes=[PrefixDetail(prefix="8.8.8.0/24", cidr="/24", ip_version=4, route_origin="AS15169", visibility="100%")],
            cidr_blocks=["/24"],
            ipv4_ranges=["8.8.8.0/24"],
            ipv6_ranges=[],
            number_of_prefixes=1,
            number_of_advertised_networks=1,
            route_origin_asn="AS15169",
            prefix_statistics={},
            route_visibility="High",
            provenance=dummy_prov
        ),
        isp_profile=ISPProfile(
            isp_name="Google LLC",
            country="US",
            registry_information="ARIN",
            network_description="Google Backbone",
            organization_type="Hosting",
            business_category="Cloud",
            provenance=dummy_prov
        ),
        peering_intelligence=PeeringIntelligence(
            upstream_providers=[], downstream_networks=[], internet_exchanges=[], peering_networks=[],
            neighbor_asns=[], transit_providers=[], as_relationship_graph={}, peering_statistics={},
            transit_analysis="Analysis", provenance=dummy_prov
        ),
        multi_asn_detection=MultiASNDetection(
            has_multiple_asns=False, organization_name="Google", associated_asns=[], organization_mapping={},
            total_asns_owned=1, provenance=dummy_prov
        ),
        whois_intelligence=WHOISIntelligence(
            net_range="8.8.8.0 - 8.8.8.255", cidr="8.8.8.0/24", parent_organization="Google",
            registration_date="2000-01-01", updated_date="2025-01-01", registry="ARIN",
            address="Mountain View", technical_contacts=[], provenance=dummy_prov
        ),
        bgp_intelligence=BGPIntelligence(
            origin_asn="AS15169", prefix_history=[], route_changes_count=0, prefix_hijacking_indicators=False,
            route_stability_score=100, rpki_status="VALID", roa_validation=True, historical_announcements=[],
            provenance=dummy_prov
        ),
        dns_intelligence=DNSIntelligence(
            ptr_lookup="dns.google", reverse_dns="dns.google", forward_validation=True,
            hostname_discovery=["dns.google"], dns_consistency_check="CONSISTENT", provenance=dummy_prov
        ),
        ai_risk_analysis=AIRiskAnalysis(
            isp_risk_score=15, abuse_confidence_score=5, reputation_score=95, trust_level="High Risk",
            threat_indicators={}, public_incidents=[], security_reputation_summary="Good",
            executive_summary="Executive Summary", provenance=dummy_prov
        )
    )

    pdf_bytes = pdf_report_generator.generate_pdf(report)
    assert pdf_bytes is not None
    assert len(pdf_bytes) > 1000 # Valid non-empty PDF file generated
    assert pdf_bytes.startswith(b"%PDF")
