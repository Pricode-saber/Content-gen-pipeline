from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import inch
import io


def export_pdf(content):
    """Export content as a PDF file in memory buffer."""
    buffer = io.BytesIO()

    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        leftMargin=1 * inch,
        rightMargin=1 * inch,
        topMargin=1 * inch,
        bottomMargin=1 * inch
    )

    styles = getSampleStyleSheet()

    # Create a custom style for body text with better spacing
    body_style = ParagraphStyle(
        "BodyText2",
        parent=styles["BodyText"],
        fontSize=11,
        leading=14,
        spaceAfter=8
    )

    story = []

    # Add a title
    story.append(Paragraph("Generated Content", styles["Title"]))
    story.append(Spacer(1, 12))

    # Split by double newlines and add paragraphs
    paragraphs = content.split("\n\n")
    for para in paragraphs:
        lines = para.strip().split("\n")
        for line in lines:
            line = line.strip()
            if not line:
                continue
            if line.startswith("## "):
                story.append(Paragraph(line[3:], styles["Heading2"]))
            elif line.startswith("# "):
                story.append(Paragraph(line[2:], styles["Heading1"]))
            elif line.startswith("### "):
                story.append(Paragraph(line[4:], styles["Heading3"]))
            else:
                # Escape HTML entities for reportlab
                safe_line = line.replace("&", "&amp;").replace("<", "<").replace(">", ">")
                story.append(Paragraph(safe_line.replace("\n", "<br/>"), body_style))

    doc.build(story)
    buffer.seek(0)
    return buffer
