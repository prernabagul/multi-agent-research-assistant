from agents.query_expander import query_expander
from tools.search_tool import web_search
from utils.gemini import generate_response
from retrieval.rag import get_pdf_context
from agents.writer import writer_agent


def research_agent(topic, research_plan, pdf_path=None):
    """
    Collects information from the web and uploaded PDF,
    then generates a professional research report.
    """

    # Expand the research topic into multiple search queries
    queries = query_expander(topic, research_plan)

    search_queries = [
        query.strip()
        for query in queries.split("\n")
        if query.strip()
    ]

    # Perform web search
    web_information = web_search(search_queries)

    # Get relevant PDF context (if a PDF is uploaded)
    pdf_context = ""

    if pdf_path:
        pdf_context = get_pdf_context(
            pdf_path,
            topic
        )

    # Combine both knowledge sources
    combined_context = f"""
========================
📄 Uploaded PDF Knowledge
========================

{pdf_context}

========================
🌍 Live Web Knowledge
========================

{web_information}
"""

    report = writer_agent(
    topic,
    research_plan,
    combined_context
)

    return report