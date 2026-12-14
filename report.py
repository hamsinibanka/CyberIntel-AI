
from io import BytesIO
from datetime import datetime
from xml.sax.saxutils import escape
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer
)
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4

def generate_report(question, answer, sources):

    buffer = BytesIO()

    pdf = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        title="CyberIntel AI Report"
    )

    styles = getSampleStyleSheet()

    styles["Title"].textColor = colors.HexColor("#123B63")
    styles["Heading2"].textColor = colors.HexColor("#123B63")

    story = []

    def add_text(text, style="BodyText"):
        safe_text = escape(str(text)).replace("\n", "<br/>")
        story.append(Paragraph(safe_text, styles[style]))
        story.append(Spacer(1, 12))

    add_text("CyberIntel AI", "Title")
    add_text("Cybersecurity Intelligence Report")

    add_text(
        "Generated: " +
        datetime.now().strftime("%d-%m-%Y %H:%M:%S")
    )

    add_text("1. User Question", "Heading2")
    add_text(question)

    add_text("2. AI Generated Analysis", "Heading2")
    add_text(answer)

    add_text("3. Retrieved Information", "Heading2")

    if sources:
        for i, source in enumerate(sources, 1):
            add_text(f"Reference {i}", "Heading3")
            add_text(source)
    else:
        add_text("No relevant documents retrieved.")

    add_text("4. System Information", "Heading2")

    add_text(
        "LLM: Qwen 2.5 7B\n"
        "Architecture: RAG\n"
        "Vector Database: FAISS\n"
        "Platform: Ollama\n"
        "Embedding Model: all-MiniLM-L6-v2"
    )

    add_text("5. Disclaimer", "Heading2")

    add_text(
        "This report is generated for defensive "
        "cybersecurity education and awareness. "
        "AI-generated information requires verification."
    )

    pdf.build(story)

    result = buffer.getvalue()
    buffer.close()

    return result
