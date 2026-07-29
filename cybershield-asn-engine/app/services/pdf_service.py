import os
import io
from io import BytesIO

from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, HRFlowable
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT, TA_JUSTIFY

from app.schemas.report import MasterIntelligenceReport

class PDFReportGenerator:
    def generate_pdf(self, report: MasterIntelligenceReport) -> bytes:
        buffer = io.BytesIO()
        doc = SimpleDocTemplate(
            buffer,
            pagesize=letter,
            rightMargin=36,
            leftMargin=36,
            topMargin=36,
            bottomMargin=36
        )

        styles = getSampleStyleSheet()

        # Custom CyberShield Color Palette
        PRIMARY = colors.HexColor("#0F172A")    # Dark Slate
        ACCENT_BLUE = colors.HexColor("#0284C7")# Deep Cyan
        TEXT_DARK = colors.HexColor("#334155")  # Charcoal text
        BG_LIGHT = colors.HexColor("#F8FAFC")   # Light gray background
        RISK_COLOR = colors.HexColor("#EF4444") if report.ai_risk_analysis.isp_risk_score > 60 else (
            colors.HexColor("#F59E0B") if report.ai_risk_analysis.isp_risk_score > 30 else colors.HexColor("#10B981")
        )

        # Custom Typography Styles
        style_title = ParagraphStyle('CoverTitle', parent=styles['Title'], fontName='Helvetica-Bold', fontSize=26, textColor=PRIMARY, alignment=TA_LEFT, spaceAfter=8)
        style_subtitle = ParagraphStyle('CoverSubtitle', parent=styles['Normal'], fontName='Helvetica', fontSize=13, textColor=ACCENT_BLUE, spaceAfter=20)
        style_h1 = ParagraphStyle('SectionHeading', parent=styles['Heading1'], fontName='Helvetica-Bold', fontSize=16, textColor=PRIMARY, spaceBefore=15, spaceAfter=10)
        style_h2 = ParagraphStyle('SubSectionHeading', parent=styles['Heading2'], fontName='Helvetica-Bold', fontSize=12, textColor=ACCENT_BLUE, spaceBefore=10, spaceAfter=6)
        style_body = ParagraphStyle('Body', parent=styles['Normal'], fontName='Helvetica', fontSize=10, textColor=TEXT_DARK, leading=14, spaceAfter=8, alignment=TA_LEFT)
        style_exec = ParagraphStyle('ExecutiveSummary', parent=styles['Normal'], fontName='Helvetica-Oblique', fontSize=10.5, textColor=PRIMARY, leading=15, spaceAfter=12)

        story = []

        # --- HEADER / COVER CARD ---
        story.append(Paragraph("CYBERSHIELD AI", style_subtitle))
        story.append(Paragraph("ASN & ISP Intelligence Report", style_title))
        story.append(HRFlowable(width="100%", thickness=3, color=ACCENT_BLUE, spaceAfter=15))

        # Metadata Table
        meta_data = [
            [Paragraph("<b>Target IP:</b>", style_body), Paragraph(f"<font color='#0284C7'><b>{report.input_ip}</b></font> (v{report.ip_version})", style_body),
             Paragraph("<b>Job ID:</b>", style_body), Paragraph(report.job_id, style_body)],
            [Paragraph("<b>ASN Number:</b>", style_body), Paragraph(f"AS{report.asn_details.asn_number}", style_body),
             Paragraph("<b>Timestamp:</b>", style_body), Paragraph(report.timestamp[:19].replace("T", " "), style_body)],
            [Paragraph("<b>Organization:</b>", style_body), Paragraph(report.asn_details.organization, style_body),
             Paragraph("<b>Registry:</b>", style_body), Paragraph(report.asn_details.registry, style_body)]
        ]
        meta_table = Table(meta_data, colWidths=[100, 180, 80, 180])
        meta_table.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), BG_LIGHT),
            ('BOX', (0,0), (-1,-1), 1, colors.HexColor("#CBD5E1")),
            ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
            ('PADDING', (0,0), (-1,-1), 6),
        ]))
        story.append(meta_table)
        story.append(Spacer(1, 15))

        # --- EXECUTIVE SUMMARY & RISK ASSESSMENT ---
        story.append(Paragraph("1. AI Threat & Risk Assessment", style_h1))
        
        risk_score_text = f"<font size='18' color='{RISK_COLOR.hexval()}'><b>{report.ai_risk_analysis.isp_risk_score} / 100</b></font>"
        trust_text = f"<b>{report.ai_risk_analysis.trust_level}</b>"
        
        risk_box_data = [
            [Paragraph("<b>Risk Score Index</b>", style_body), Paragraph("<b>Trust Level</b>", style_body), Paragraph("<b>Abuse Confidence</b>", style_body)],
            [Paragraph(risk_score_text, style_body), Paragraph(trust_text, style_body), Paragraph(f"{report.ai_risk_analysis.abuse_confidence_score}%", style_body)]
        ]
        risk_box_table = Table(risk_box_data, colWidths=[180, 180, 180])
        risk_box_table.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#F1F5F9")),
            ('BOX', (0,0), (-1,-1), 1, colors.HexColor("#94A3B8")),
            ('ALIGN', (0,0), (-1,-1), 'CENTER'),
            ('PADDING', (0,0), (-1,-1), 8),
        ]))
        story.append(risk_box_table)
        story.append(Spacer(1, 10))

        story.append(Paragraph("<b>Executive Summary:</b>", style_h2))
        story.append(Paragraph(report.ai_risk_analysis.executive_summary, style_exec))
        story.append(Spacer(1, 10))

        # --- MODULE 1 & 3: ASN & ISP PROFILE ---
        story.append(Paragraph("2. ASN & ISP Intelligence Profile", style_h1))
        
        asn_isp_data = [
            [Paragraph("<b>Parameter</b>", style_body), Paragraph("<b>Intelligence Value</b>", style_body)],
            [Paragraph("ASN Name", style_body), Paragraph(report.asn_details.asn_name, style_body)],
            [Paragraph("ISP Name", style_body), Paragraph(report.isp_profile.isp_name, style_body)],
            [Paragraph("Parent Organization", style_body), Paragraph(report.isp_profile.parent_organization or "N/A", style_body)],
            [Paragraph("Headquarters", style_body), Paragraph(report.isp_profile.headquarters or "N/A", style_body)],
            [Paragraph("Business Category", style_body), Paragraph(report.isp_profile.business_category, style_body)],
            [Paragraph("Abuse Contact Email", style_body), Paragraph(report.isp_profile.abuse_contact or "N/A", style_body)],
            [Paragraph("NOC Contact Email", style_body), Paragraph(report.isp_profile.noc_contact or "N/A", style_body)]
        ]
        asn_isp_table = Table(asn_isp_data, colWidths=[180, 360])
        asn_isp_table.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (1,0), ACCENT_BLUE),
            ('TEXTCOLOR', (0,0), (1,0), colors.white),
            ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#CBD5E1")),
            ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, BG_LIGHT]),
            ('PADDING', (0,0), (-1,-1), 5),
        ]))
        story.append(asn_isp_table)
        story.append(Spacer(1, 15))

        # --- BGP & PREFIX ENUMERATION ---
        story.append(Paragraph("3. BGP Routing & Announced Prefixes", style_h1))
        
        bgp_summary = (
            f"<b>Origin ASN:</b> {report.bgp_intelligence.origin_asn} | "
            f"<b>RPKI ROA Status:</b> <font color='{'#10B981' if report.bgp_intelligence.rpki_status == 'VALID' else '#EF4444'}'><b>{report.bgp_intelligence.rpki_status}</b></font> | "
            f"<b>Route Stability Score:</b> {report.bgp_intelligence.route_stability_score}/100"
        )
        story.append(Paragraph(bgp_summary, style_body))
        story.append(Spacer(1, 8))

        prefix_rows = [[Paragraph("<b>Announced Prefix</b>", style_body), Paragraph("<b>CIDR</b>", style_body), Paragraph("<b>Origin AS</b>", style_body), Paragraph("<b>Visibility</b>", style_body)]]
        for p in report.prefix_enumeration.announced_prefixes:
            prefix_rows.append([
                Paragraph(p.prefix, style_body),
                Paragraph(p.cidr, style_body),
                Paragraph(p.route_origin, style_body),
                Paragraph(p.visibility, style_body)
            ])
        
        prefix_table = Table(prefix_rows, colWidths=[160, 60, 100, 220])
        prefix_table.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,0), PRIMARY),
            ('TEXTCOLOR', (0,0), (-1,0), colors.white),
            ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#CBD5E1")),
            ('PADDING', (0,0), (-1,-1), 5),
        ]))
        story.append(prefix_table)
        story.append(Spacer(1, 15))

        # --- DATA PROVENANCE AUDIT TABLE ---
        story.append(Paragraph("4. Data Provenance & Audit Trail", style_h1))
        prov_rows = [[Paragraph("<b>Module</b>", style_body), Paragraph("<b>Source Name</b>", style_body), Paragraph("<b>Confidence Score</b>", style_body), Paragraph("<b>Method</b>", style_body)]]
        
        modules = [
            ("ASN Resolution", report.asn_details.provenance),
            ("BGP Intelligence", report.bgp_intelligence.provenance),
            ("ISP Profile", report.isp_profile.provenance),
            ("Peering Intelligence", report.peering_intelligence.provenance),
            ("WHOIS / RDAP", report.whois_intelligence.provenance),
            ("AI Risk Engine", report.ai_risk_analysis.provenance),
        ]
        for m_name, prov in modules:
            prov_rows.append([
                Paragraph(m_name, style_body),
                Paragraph(prov.source_name, style_body),
                Paragraph(f"{int(prov.confidence_score*100)}%", style_body),
                Paragraph(prov.retrieval_method, style_body)
            ])

        prov_table = Table(prov_rows, colWidths=[130, 170, 100, 140])
        prov_table.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#475569")),
            ('TEXTCOLOR', (0,0), (-1,0), colors.white),
            ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#CBD5E1")),
            ('PADDING', (0,0), (-1,-1), 5),
        ]))
        story.append(prov_table)

        doc.build(story)
        pdf_bytes = buffer.getvalue()
        buffer.close()
        return pdf_bytes

pdf_report_generator = PDFReportGenerator()
