import os
import io
from io import BytesIO

from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT

from app.schemas.report import MasterDiscoveryReport

class PDFReportGenerator:
    def generate_pdf(self, report: MasterDiscoveryReport) -> bytes:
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

        # Color Palette
        PRIMARY = colors.HexColor("#0F172A")    # Dark Slate
        ACCENT_BLUE = colors.HexColor("#0284C7")# Deep Cyan
        TEXT_DARK = colors.HexColor("#334155")  # Charcoal text
        BG_LIGHT = colors.HexColor("#F8FAFC")   # Light gray
        EXPOSURE_COLOR = colors.HexColor("#10B981") if report.security_posture_assessment.exposure_score < 30 else colors.HexColor("#F59E0B")

        # Custom Typography Styles
        style_title = ParagraphStyle('CoverTitle', parent=styles['Title'], fontName='Helvetica-Bold', fontSize=22, textColor=PRIMARY, alignment=TA_LEFT, spaceAfter=6)
        style_subtitle = ParagraphStyle('CoverSubtitle', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=12, textColor=ACCENT_BLUE, spaceAfter=15)
        style_h1 = ParagraphStyle('SectionHeading', parent=styles['Heading1'], fontName='Helvetica-Bold', fontSize=14, textColor=PRIMARY, spaceBefore=14, spaceAfter=8)
        style_h2 = ParagraphStyle('SubSectionHeading', parent=styles['Heading2'], fontName='Helvetica-Bold', fontSize=11, textColor=ACCENT_BLUE, spaceBefore=8, spaceAfter=4)
        style_body = ParagraphStyle('Body', parent=styles['Normal'], fontName='Helvetica', fontSize=9.5, textColor=TEXT_DARK, leading=13, spaceAfter=6)
        style_exec = ParagraphStyle('ExecutiveSummary', parent=styles['Normal'], fontName='Helvetica-Oblique', fontSize=10, textColor=PRIMARY, leading=14, spaceAfter=10)

        story = []

        # --- HEADER / COVER CARD ---
        story.append(Paragraph("CYBERSHIELD AI PLATFORM", style_subtitle))
        story.append(Paragraph("Network Security Posture & Asset Inventory Report", style_title))
        story.append(HRFlowable(width="100%", thickness=2.5, color=ACCENT_BLUE, spaceAfter=12))

        # Metadata & Exposure Score Table
        exposure_badge = f"<font color='{EXPOSURE_COLOR.hexval()}'><b>{report.security_posture_assessment.exposure_score} / 100</b></font>"
        posture_badge = f"<b>{report.security_posture_assessment.overall_security_posture}</b>"

        meta_data = [
            [Paragraph("<b>Target Scope:</b>", style_body), Paragraph(f"<font color='#0284C7'><b>{report.target}</b></font>", style_body),
             Paragraph("<b>Exposure Score:</b>", style_body), Paragraph(exposure_badge, style_body)],
            [Paragraph("<b>Discovered Assets:</b>", style_body), Paragraph(f"<b>{len(report.inventory)} Assets</b>", style_body),
             Paragraph("<b>Posture Grade:</b>", style_body), Paragraph(posture_badge, style_body)],
            [Paragraph("<b>Security Controls:</b>", style_body), Paragraph(f"<b>{report.security_infrastructure.total_controls_identified} Controls</b>", style_body),
             Paragraph("<b>Timestamp:</b>", style_body), Paragraph(report.scan_timestamp[:19].replace("T", " "), style_body)]
        ]
        meta_table = Table(meta_data, colWidths=[110, 170, 100, 160])
        meta_table.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), BG_LIGHT),
            ('BOX', (0,0), (-1,-1), 1, colors.HexColor("#CBD5E1")),
            ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
            ('PADDING', (0,0), (-1,-1), 5),
        ]))
        story.append(meta_table)
        story.append(Spacer(1, 10))

        # --- EXECUTIVE SUMMARY ---
        story.append(Paragraph("1. Executive Posture Assessment", style_h1))
        story.append(Paragraph(report.security_posture_assessment.executive_summary, style_exec))
        story.append(Spacer(1, 8))

        # --- DEVICE & OS INVENTORY TABLE ---
        story.append(Paragraph("2. Device & OS Asset Inventory", style_h1))
        dev_rows = [[Paragraph("<b>Device ID</b>", style_body), Paragraph("<b>IP Address</b>", style_body), Paragraph("<b>Device Type</b>", style_body), Paragraph("<b>OS / Vendor</b>", style_body), Paragraph("<b>Network Role</b>", style_body)]]
        for dev in report.devices:
            dev_rows.append([
                Paragraph(dev.device_id, style_body),
                Paragraph(dev.ip_address, style_body),
                Paragraph(dev.device_type, style_body),
                Paragraph(f"{dev.operating_system} ({dev.vendor})", style_body),
                Paragraph(dev.network_role, style_body)
            ])
        dev_table = Table(dev_rows, colWidths=[100, 95, 105, 125, 115])
        dev_table.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,0), PRIMARY),
            ('TEXTCOLOR', (0,0), (-1,0), colors.white),
            ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#CBD5E1")),
            ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, BG_LIGHT]),
            ('PADDING', (0,0), (-1,-1), 4),
        ]))
        story.append(dev_table)
        story.append(Spacer(1, 12))

        # --- SECURITY CONTROLS INFRASTRUCTURE ---
        story.append(Paragraph("3. Security Infrastructure Catalog (Firewalls, WAFs, IDS/IPS)", style_h1))
        sec_rows = [[Paragraph("<b>Control ID</b>", style_body), Paragraph("<b>Type</b>", style_body), Paragraph("<b>Vendor / Product</b>", style_body), Paragraph("<b>Position</b>", style_body)]]
        for fw in report.security_infrastructure.firewalls:
            sec_rows.append([Paragraph(fw.control_id, style_body), Paragraph(fw.control_type, style_body), Paragraph(f"{fw.vendor} {fw.product_family}", style_body), Paragraph(fw.deployment_position, style_body)])
        for ips in report.security_infrastructure.ids_ips_controls:
            sec_rows.append([Paragraph(ips.control_id, style_body), Paragraph(ips.control_type, style_body), Paragraph(f"{ips.vendor} {ips.product_family}", style_body), Paragraph(ips.deployment_position, style_body)])
        for waf in report.security_infrastructure.wafs:
            sec_rows.append([Paragraph("WAF-001", style_body), Paragraph("WAF", style_body), Paragraph(waf.vendor, style_body), Paragraph(waf.deployment_type, style_body)])

        sec_table = Table(sec_rows, colWidths=[90, 80, 200, 170])
        sec_table.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,0), ACCENT_BLUE),
            ('TEXTCOLOR', (0,0), (-1,0), colors.white),
            ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#CBD5E1")),
            ('PADDING', (0,0), (-1,-1), 4),
        ]))
        story.append(sec_table)
        story.append(Spacer(1, 12))

        # --- LEAST-PRIVILEGE HARDENING RECOMMENDATIONS ---
        story.append(Paragraph("4. Defensive Least-Privilege Remediation Actions", style_h1))
        for idx, action in enumerate(report.security_posture_assessment.remediation_actions, start=1):
            story.append(Paragraph(f"<b>Action {idx} [{action.get('target_device')}]:</b> {action.get('rationale')}", style_body))

        doc.build(story)
        pdf_bytes = buffer.getvalue()
        buffer.close()
        return pdf_bytes

pdf_report_generator = PDFReportGenerator()
