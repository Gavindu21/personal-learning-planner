from langchain.tools import Tool
from youtubesearchpython import VideosSearch
import json

def youtube_search(query: str, max_results: int = 3) -> str:
    """
    Searches YouTube for videos based on a query and returns the top results.
    The query should be a simple search string.
    For example, "What is Generative AI".
    """
    try:
        videos_search = VideosSearch(query, limit=max_results)
        results = videos_search.result()

        # Format the results into a clean string
        formatted_results = []
        for video in results['result']:
            title = video['title']
            link = video['link']
            formatted_results.append(f"Title: {title}\nLink: {link}\n")

        if not formatted_results:
            return "No YouTube videos found for that query."

        return "\n".join(formatted_results)

    except Exception as e:
        return f"An error occurred during YouTube search: {e}"


# Create a LangChain Tool from our function
youtube_search_tool = Tool(
    name="youtube_search_tool",
    func=youtube_search,
    description="Use this tool to search for YouTube videos on a given topic. It returns a list of video titles and links."
)