from utils.gemini import generate_response


def query_expander(topic, research_plan):
    """
    Generates intelligent search queries
    based on the research topic and outline.
    """

    prompt = f"""
You are an expert search strategist.

Research Topic:
{topic}

Research Outline:
{research_plan}

Your task:

Generate search queries that will help gather
high-quality information for every section.

Rules:

- One query per line
- No numbering
- No explanations
- Each query should be specific

Example:

Artificial Intelligence History

Artificial Intelligence Applications

Artificial Intelligence Challenges

Artificial Intelligence Future
"""

    return generate_response(prompt)
