from io import BytesIO
from datetime import datetime

from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer


def create_pdf(topic, report, sources):
    """
    Returns PDF as bytes so Streamlit can download it directly.
    """

    buffer = BytesIO()

    doc = SimpleDocTemplate(buffer)

    styles = getSampleStyleSheet()

    story = []

    # Title
    story.append(
        Paragraph("Multi-Agent Research Assistant", styles["Title"])
    )

    story.append(Spacer(1, 12))

    # Topic
    story.append(
        Paragraph(f"<b>Research Topic:</b> {topic}", styles["Heading2"])
    )

    story.append(
        Paragraph(
            f"<b>Generated:</b> {datetime.now().strftime('%d %B %Y %H:%M')}",
            styles["Normal"]
        )
    )

    story.append(Spacer(1, 20))

    # Report
    for line in report.split("\n"):

        if line.startswith("# "):
            story.append(
                Paragraph(line[2:], styles["Heading1"])
            )

        elif line.startswith("## "):
            story.append(
                Paragraph(line[3:], styles["Heading2"])
            )

        elif line.startswith("### "):
            story.append(
                Paragraph(line[4:], styles["Heading3"])
            )

        elif line.strip():
            story.append(
                Paragraph(line, styles["BodyText"])
            )

    story.append(Spacer(1, 20))

    story.append(
        Paragraph("Sources Used", styles["Heading2"])
    )

    for source in sources:
        story.append(
            Paragraph(f"• {source}", styles["BodyText"])
        )

    doc.build(story)

    pdf = buffer.getvalue()
    buffer.close()

    return pdf