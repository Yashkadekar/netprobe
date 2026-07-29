from io import BytesIO
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT

from app.schemas.wireless import MasterWirelessReport

class WirelessPDFReportGenerator:
    def generate_pdf(self, report: MasterWirelessReport) -> bytes:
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

        PRIMARY = colors.HexColor("#0F172A")    # Dark Slate
        ACCENT_CYAN = colors.HexColor("#0891B2") # Deep Cyan
        TEXT_DARK = colors.HexColor("#334155")  # Charcoal
        BG_LIGHT = colors.HexColor("#F8FAFC")   # Light Gray
        WARNING_AMBER = colors.HexColor("#D97706")

        style_title = ParagraphStyle('CoverTitle', parent=styles['Title'], fontName='Helvetica-Bold', fontSize=20, textColor=PRIMARY, alignment=TA_LEFT, spaceAfter=4)
        style_subtitle = ParagraphStyle('CoverSubtitle', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=11, textColor=ACCENT_CYAN, spaceAfter=12)
        style_h1 = ParagraphStyle('SectionHeading', parent=styles['Heading1'], fontName='Helvetica-Bold', fontSize=13, textColor=PRIMARY, spaceBefore=12, spaceAfter=6)
        style_body = ParagraphStyle('Body', parent=styles['Normal'], fontName='Helvetica', fontSize=9, textColor=TEXT_DARK, leading=12, spaceAfter=4)
        style_exec = ParagraphStyle('ExecutiveSummary', parent=styles['Normal'], fontName='Helvetica-Oblique', fontSize=9.5, textColor=PRIMARY, leading=13, spaceAfter=8)

        story = []

        # --- HEADER ---
        story.append(Paragraph("CYBERSHIELD AI PLATFORM", style_subtitle))
        story.append(Paragraph("Wireless Infrastructure & Security Posture Report", style_title))
        story.append(HRFlowable(width="100%", thickness=2.5, color=ACCENT_CYAN, spaceAfter=10))

        # Metadata Table
        meta_data = [
            [Paragraph("<b>Target Scope:</b>", style_body), Paragraph(f"<font color='#0891B2'><b>{report.target_scope}</b></font>", style_body),
             Paragraph("<b>Risk Score:</b>", style_body), Paragraph(f"<font color='#D97706'><b>{report.composite_risk_score} / 100</b></font>", style_body)],
            [Paragraph("<b>Access Points:</b>", style_body), Paragraph(f"<b>{report.total_access_points} APs</b>", style_body),
             Paragraph("<b>Connected Clients:</b>", style_body), Paragraph(f"<b>{report.total_connected_clients} Clients</b>", style_body)],
            [Paragraph("<b>Posture Grade:</b>", style_body), Paragraph(f"<b>{report.wireless_posture_grade}</b>", style_body),
             Paragraph("<b>Audit Timestamp:</b>", style_body), Paragraph(report.timestamp[:19].replace("T", " "), style_body)]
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

        # --- ACCESS POINT INVENTORY ---
        story.append(Paragraph("1. Access Point Infrastructure Inventory", style_h1))
        ap_rows = [[Paragraph("<b>AP ID</b>", style_body), Paragraph("<b>AP Name</b>", style_body), Paragraph("<b>MAC Address</b>", style_body), Paragraph("<b>IP Address</b>", style_body), Paragraph("<b>Vendor / Model</b>", style_body)]]
        
        for ap in report.access_points:
            ap_rows.append([
                Paragraph(ap.ap_id, style_body),
                Paragraph(ap.name, style_body),
                Paragraph(ap.mac_address, style_body),
                Paragraph(ap.ip_address, style_body),
                Paragraph(f"{ap.vendor} {ap.model}", style_body)
            ])

        ap_table = Table(ap_rows, colWidths=[90, 140, 110, 95, 105])
        ap_table.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,0), PRIMARY),
            ('TEXTCOLOR', (0,0), (-1,0), colors.white),
            ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#CBD5E1")),
            ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, BG_LIGHT]),
            ('PADDING', (0,0), (-1,-1), 4),
        ]))
        story.append(ap_table)
        story.append(Spacer(1, 10))

        # --- ACCESS CONTROL & MAC FILTERING REVIEW ---
        story.append(Paragraph("2. Access Control Architecture & MAC Filtering Analysis", style_h1))
        story.append(Paragraph(f"<b>Assessment:</b> {report.access_control_analysis.mac_filtering_assessment}", style_body))
        story.append(Paragraph(report.access_control_analysis.mac_filtering_limitation_explanation, style_exec))
        story.append(Paragraph(f"<b>Recommended Architecture:</b> {report.access_control_analysis.recommended_alternative}", style_body))
        story.append(Spacer(1, 8))

        # --- WIRELESS CLIENT INVENTORY ---
        story.append(Paragraph("3. Connected Wireless Client Inventory", style_h1))
        cli_rows = [[Paragraph("<b>Client Name</b>", style_body), Paragraph("<b>MAC Address</b>", style_body), Paragraph("<b>IP Address</b>", style_body), Paragraph("<b>Assigned AP</b>", style_body), Paragraph("<b>VLAN</b>", style_body)]]
        
        for cli in report.client_inventory:
            cli_rows.append([
                Paragraph(cli.device_name, style_body),
                Paragraph(cli.mac_address, style_body),
                Paragraph(cli.ip_address, style_body),
                Paragraph(cli.assigned_ap_id, style_body),
                Paragraph(f"VLAN {cli.vlan_assignment}", style_body)
            ])

        cli_table = Table(cli_rows, colWidths=[140, 110, 100, 100, 90])
        cli_table.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,0), ACCENT_CYAN),
            ('TEXTCOLOR', (0,0), (-1,0), colors.white),
            ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#CBD5E1")),
            ('PADDING', (0,0), (-1,-1), 4),
        ]))
        story.append(cli_table)
        story.append(Spacer(1, 10))

        # --- REMEDIATION GUIDANCE ---
        story.append(Paragraph("4. Prioritized Wireless Remediation Guidance", style_h1))
        for idx, rec in enumerate(report.prioritized_remediation_actions, start=1):
            story.append(Paragraph(f"<b>{idx}.</b> {rec}", style_body))

        doc.build(story)
        pdf_bytes = buffer.getvalue()
        buffer.close()
        return pdf_bytes

wireless_pdf_service = WirelessPDFReportGenerator()
