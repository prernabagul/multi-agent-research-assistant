from utils.gemini import generate_response


def writer_agent(
    topic,
    research_plan,
    combined_context
):
    """
    Generates the final research report.
    """

    prompt = f"""
You are an expert AI researcher and technical writer.

Research Topic:
{topic}

Research Outline:
{research_plan}

Knowledge Base:
{combined_context}

Your objective is to generate a professional research report.

Priority Rules:

1. Treat the uploaded PDF as the PRIMARY source of information.

2. Use live web information ONLY to fill missing information.

3. Never contradict the uploaded PDF.

4. If the PDF does not contain enough information,
   supplement it using the web.

5. If neither source contains the required information,
   clearly mention that the information is unavailable.

6. Do NOT invent facts.

7. Remove duplicate information.

8. Write professionally using Markdown.

The report must contain:

# Introduction

# Main Discussion

# Key Takeaways

# Conclusion

Return ONLY the final research report.
"""

    return generate_response(prompt)