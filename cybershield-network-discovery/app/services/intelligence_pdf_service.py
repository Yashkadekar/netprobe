from io import BytesIO
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT

from app.schemas.intelligence import MasterIntelligenceReport

class IntelligencePDFReportGenerator:
    def generate_pdf(self, report: MasterIntelligenceReport) -> bytes:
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
        ACCENT_INDIGO = colors.HexColor("#4F46E5") # Deep Indigo
        TEXT_DARK = colors.HexColor("#334155")  # Charcoal
        BG_LIGHT = colors.HexColor("#F8FAFC")   # Light Gray

        style_title = ParagraphStyle('CoverTitle', parent=styles['Title'], fontName='Helvetica-Bold', fontSize=20, textColor=PRIMARY, alignment=TA_LEFT, spaceAfter=4)
        style_subtitle = ParagraphStyle('CoverSubtitle', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=11, textColor=ACCENT_INDIGO, spaceAfter=12)
        style_h1 = ParagraphStyle('SectionHeading', parent=styles['Heading1'], fontName='Helvetica-Bold', fontSize=13, textColor=PRIMARY, spaceBefore=12, spaceAfter=6)
        style_body = ParagraphStyle('Body', parent=styles['Normal'], fontName='Helvetica', fontSize=9, textColor=TEXT_DARK, leading=12, spaceAfter=4)
        style_exec = ParagraphStyle('ExecutiveSummary', parent=styles['Normal'], fontName='Helvetica-Oblique', fontSize=9.5, textColor=PRIMARY, leading=13, spaceAfter=8)

        story = []

        # --- HEADER ---
        story.append(Paragraph("CYBERSHIELD AI PLATFORM", style_subtitle))
        story.append(Paragraph("Central Intelligence, Risk Scoring & Analytics Report", style_title))
        story.append(HRFlowable(width="100%", thickness=2.5, color=ACCENT_INDIGO, spaceAfter=10))

        # Metadata Table
        meta_data = [
            [Paragraph("<b>Target Scope:</b>", style_body), Paragraph(f"<font color='#4F46E5'><b>{report.target_scope}</b></font>", style_body),
             Paragraph("<b>Overall Risk Score:</b>", style_body), Paragraph(f"<b>{report.risk_assessment.overall_risk_score} / 100</b>", style_body)],
            [Paragraph("<b>Classified Assets:</b>", style_body), Paragraph(f"<b>{len(report.device_classifications)} Devices</b>", style_body),
             Paragraph("<b>Severity Rating:</b>", style_body), Paragraph(f"<b>{report.risk_assessment.severity_rating}</b>", style_body)],
            [Paragraph("<b>Anomalies Detected:</b>", style_body), Paragraph(f"<b>{len(report.anomalies)} Findings</b>", style_body),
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

        # --- AI EXECUTIVE SUMMARY ---
        story.append(Paragraph("1. AI LLM Executive Synthesis", style_h1))
        story.append(Paragraph(report.llm_summaries.executive_summary, style_exec))
        story.append(Spacer(1, 6))

        # --- ML ASSET CLASSIFICATION TABLE ---
        story.append(Paragraph("2. ML Asset & OS Classification Matrix", style_h1))
        dev_rows = [[Paragraph("<b>Asset ID</b>", style_body), Paragraph("<b>IP Address</b>", style_body), Paragraph("<b>Predicted Type</b>", style_body), Paragraph("<b>OS Prediction</b>", style_body), Paragraph("<b>Confidence</b>", style_body)]]
        
        for idx, dev in enumerate(report.device_classifications):
            os_pred = report.os_predictions[idx].predicted_os if idx < len(report.os_predictions) else "Linux 5.15"
            dev_rows.append([
                Paragraph(dev.asset_id, style_body),
                Paragraph(dev.ip_address, style_body),
                Paragraph(dev.predicted_device_type, style_body),
                Paragraph(os_pred, style_body),
                Paragraph(f"<b>{dev.confidence_score*100:.0f}%</b>", style_body)
            ])

        dev_table = Table(dev_rows, colWidths=[100, 95, 135, 120, 85])
        dev_table.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,0), PRIMARY),
            ('TEXTCOLOR', (0,0), (-1,0), colors.white),
            ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#CBD5E1")),
            ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, BG_LIGHT]),
            ('PADDING', (0,0), (-1,-1), 4),
        ]))
        story.append(dev_table)
        story.append(Spacer(1, 10))

        # --- ANOMALY DETECTION ---
        story.append(Paragraph("3. Unsupervised ML Anomaly Detection Findings", style_h1))
        anom_rows = [[Paragraph("<b>Anomaly ID</b>", style_body), Paragraph("<b>Affected Asset</b>", style_body), Paragraph("<b>Type / Severity</b>", style_body), Paragraph("<b>Description</b>", style_body)]]
        
        for a in report.anomalies:
            anom_rows.append([
                Paragraph(f"<b>{a.anomaly_id}</b>", style_body),
                Paragraph(a.affected_asset, style_body),
                Paragraph(f"{a.anomaly_type} ({a.severity})", style_body),
                Paragraph(a.description[:75] + "...", style_body)
            ])

        anom_table = Table(anom_rows, colWidths=[90, 95, 135, 215])
        anom_table.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,0), ACCENT_INDIGO),
            ('TEXTCOLOR', (0,0), (-1,0), colors.white),
            ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#CBD5E1")),
            ('PADDING', (0,0), (-1,-1), 4),
        ]))
        story.append(anom_table)
        story.append(Spacer(1, 10))

        # --- REMEDIATION GUIDANCE ---
        story.append(Paragraph("4. Prioritized Actionable Recommendations", style_h1))
        for idx, rec in enumerate(report.prioritized_remediations, start=1):
            story.append(Paragraph(f"<b>{idx}.</b> {rec}", style_body))

        doc.build(story)
        pdf_bytes = buffer.getvalue()
        buffer.close()
        return pdf_bytes

intelligence_pdf_service = IntelligencePDFReportGenerator()
