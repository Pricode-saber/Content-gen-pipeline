from docx import Document
import io


def export_docx(content):
    """Export content as a DOCX file in memory buffer."""
    doc = Document()
    doc.add_heading("Generated Content", level=1)

    # Split by double newlines to preserve paragraph structure
    paragraphs = content.split("\n\n")
    for para in paragraphs:
        lines = para.strip().split("\n")
        for line in lines:
            line = line.strip()
            if line.startswith("## "):
                doc.add_heading(line[3:], level=2)
            elif line.startswith("# "):
                doc.add_heading(line[2:], level=1)
            elif line.startswith("### "):
                doc.add_heading(line[4:], level=3)
            elif line.startswith("- ") or line.startswith("* "):
                doc.add_paragraph(line[2:], style="List Bullet")
            else:
                doc.add_paragraph(line)

    buffer = io.BytesIO()
    doc.save(buffer)
    buffer.seek(0)
    return buffer
