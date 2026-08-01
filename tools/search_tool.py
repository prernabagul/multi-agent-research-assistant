from duckduckgo_search import DDGS


def web_search(search_queries):
    """
    Searches the web using multiple search queries.
    """

    collected_information = ""

    with DDGS() as ddgs:

        for query in search_queries:

            results = ddgs.text(
                query,
                max_results=3
            )

            collected_information += f"""

========================

SEARCH QUERY:

{query}

========================

"""

            for result in results:

                collected_information += f"""

Title:
{result.get("title","")}

Content:
{result.get("body","")}

Source:
{result.get("href","")}

--------------------------------

"""

    return collected_information
