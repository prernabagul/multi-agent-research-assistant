from utils.gemini import generate_response


def planner_agent(topic):
    """
    Creates a structured research plan for the given topic.
    """

    prompt = f"""
    You are an expert research planner.

    Your job is NOT to explain the topic.

    Your job is ONLY to create a professional research outline.

    Topic:
    {topic}

    Generate 8-10 logical research sections.

    Return ONLY the headings.

    Example:

    1. Introduction
    2. History and Evolution
    3. Core Concepts
    4. Technologies Used
    5. Applications
    6. Advantages
    7. Challenges
    8. Current Trends
    9. Future Scope
    10. Conclusion
    """

    return generate_response(prompt)