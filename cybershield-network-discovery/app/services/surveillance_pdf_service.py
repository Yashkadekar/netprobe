from io import BytesIO
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT

from app.schemas.surveillance import MasterSurveillanceReport

class SurveillancePDFReportGenerator:
    def generate_pdf(self, report: MasterSurveillanceReport) -> bytes:
        buffer = BytesIO()
        doc = SimpleDocTemplate(
            buffer,
            pagesize=letter,
            rightMargin=36,
            leftMargin=36,
            topMargin=36,
            bottomMargin=36
        )

        styles = getSampleStyleSheet()

        PRIMARY = colors.HexColor("#0F172A")     # Dark Slate
        ACCENT_PURPLE = colors.HexColor("#7C3AED")# Deep Violet
        TEXT_DARK = colors.HexColor("#334155")   # Charcoal
        BG_LIGHT = colors.HexColor("#F8FAFC")    # Light Gray
        RED_ALERT = colors.HexColor("#DC2626")   # Critical Red

        style_title = ParagraphStyle('CoverTitle', parent=styles['Title'], fontName='Helvetica-Bold', fontSize=20, textColor=PRIMARY, alignment=TA_LEFT, spaceAfter=4)
        style_subtitle = ParagraphStyle('CoverSubtitle', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=11, textColor=ACCENT_PURPLE, spaceAfter=12)
        style_h1 = ParagraphStyle('SectionHeading', parent=styles['Heading1'], fontName='Helvetica-Bold', fontSize=13, textColor=PRIMARY, spaceBefore=12, spaceAfter=6)
        style_body = ParagraphStyle('Body', parent=styles['Normal'], fontName='Helvetica', fontSize=9, textColor=TEXT_DARK, leading=12, spaceAfter=4)
        style_exec = ParagraphStyle('ExecutiveSummary', parent=styles['Normal'], fontName='Helvetica-Oblique', fontSize=9.5, textColor=PRIMARY, leading=13, spaceAfter=8)

        story = []

        # --- HEADER ---
        story.append(Paragraph("CYBERSHIELD AI PLATFORM", style_subtitle))
        story.append(Paragraph("Surveillance & IoT Asset Inventory Audit Report", style_title))
        story.append(HRFlowable(width="100%", thickness=2.5, color=ACCENT_PURPLE, spaceAfter=10))

        # Metadata Table
        meta_data = [
            [Paragraph("<b>Target Scope:</b>", style_body), Paragraph(f"<font color='#7C3AED'><b>{report.target_scope}</b></font>", style_body),
             Paragraph("<b>Total Assets:</b>", style_body), Paragraph(f"<b>{report.total_surveillance_devices} Devices</b>", style_body)],
            [Paragraph("<b>Critical CVEs:</b>", style_body), Paragraph(f"<font color='#DC2626'><b>{report.critical_vulnerabilities_count} Advisories</b></font>", style_body),
             Paragraph("<b>Audit Date:</b>", style_body), Paragraph(report.timestamp[:19].replace("T", " "), style_body)]
        ]
        meta_table = Table(meta_data, colWidths=[110, 170, 100, 160])
        meta_table.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), BG_LIGHT),
            ('BOX', (0,0), (-1,-1), 1, colors.HexColor("#CBD5E1")),
            ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
            ('PADDING', (0,0), (-1,-1), 4),
        ]))
        story.append(meta_table)
        story.append(Spacer(1, 10))

        # --- EXECUTIVE SUMMARY ---
        story.append(Paragraph("1. Executive Summary & AI Asset Analysis", style_h1))
        story.append(Paragraph(report.ai_analysis.executive_summary, style_exec))
        story.append(Spacer(1, 6))

        # --- SURVEILLANCE DEVICE INVENTORY ---
        story.append(Paragraph("2. Surveillance & IoT Asset Master Inventory", style_h1))
        dev_rows = [[Paragraph("<b>Asset ID</b>", style_body), Paragraph("<b>IP Address</b>", style_body), Paragraph("<b>Device Type</b>", style_body), Paragraph("<b>Vendor / Model</b>", style_body), Paragraph("<b>Risk Rating</b>", style_body)]]
        
        for dev in report.device_inventory:
            risk_color = RED_ALERT.hexval() if dev.risk_rating == "CRITICAL" else "#F59E0B"
            dev_rows.append([
                Paragraph(dev.asset_id, style_body),
                Paragraph(dev.ip_address, style_body),
                Paragraph(dev.device_type, style_body),
                Paragraph(f"{dev.vendor} {dev.model}", style_body),
                Paragraph(f"<font color='{risk_color}'><b>{dev.risk_rating} ({dev.composite_risk_score})</b></font>", style_body)
            ])

        dev_table = Table(dev_rows, colWidths=[110, 95, 130, 115, 90])
        dev_table.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,0), PRIMARY),
            ('TEXTCOLOR', (0,0), (-1,0), colors.white),
            ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#CBD5E1")),
            ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, BG_LIGHT]),
            ('PADDING', (0,0), (-1,-1), 4),
        ]))
        story.append(dev_table)
        story.append(Spacer(1, 10))

        # --- VULNERABILITY ANALYSIS ---
        story.append(Paragraph("3. Correlated Public Vulnerability Advisories (CVE)", style_h1))
        vuln_rows = [[Paragraph("<b>CVE ID</b>", style_body), Paragraph("<b>CVSS Score</b>", style_body), Paragraph("<b>Summary</b>", style_body), Paragraph("<b>Fixed Version</b>", style_body)]]
        
        for dev in report.device_inventory:
            for v in dev.correlated_vulnerabilities:
                vuln_rows.append([
                    Paragraph(f"<b>{v.cve_id}</b>", style_body),
                    Paragraph(f"<font color='#DC2626'><b>{v.severity_cvss}</b></font>", style_body),
                    Paragraph(v.summary[:80] + "...", style_body),
                    Paragraph(v.fixed_version, style_body)
                ])

        if len(vuln_rows) > 1:
            vuln_table = Table(vuln_rows, colWidths=[100, 75, 235, 130])
            vuln_table.setStyle(TableStyle([
                ('BACKGROUND', (0,0), (-1,0), ACCENT_PURPLE),
                ('TEXTCOLOR', (0,0), (-1,0), colors.white),
                ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#CBD5E1")),
                ('PADDING', (0,0), (-1,-1), 4),
            ]))
            story.append(vuln_table)
        else:
            story.append(Paragraph("No public CVE advisories correlated for current firmware.", style_body))

        story.append(Spacer(1, 10))

        # --- REMEDIATION GUIDANCE ---
        story.append(Paragraph("4. Recommended Hardening Actions", style_h1))
        for idx, rec in enumerate(report.ai_analysis.remediation_recommendations, start=1):
            story.append(Paragraph(f"<b>{idx}.</b> {rec}", style_body))

        doc.build(story)
        pdf_bytes = buffer.getvalue()
        buffer.close()
        return pdf_bytes

surveillance_pdf_service = SurveillancePDFReportGenerator()
