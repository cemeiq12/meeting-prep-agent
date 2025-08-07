import json
import os
import requests
from langchain.tools import tool


class SearchTools:
    """Search tools for gathering information about meeting participants and companies"""

    @staticmethod
    def get_tools():
        """Return list of available search tools"""
        return [
            SearchTools.search_internet,
            SearchTools.search_news,
            SearchTools.search_company_info
        ]

    @tool("Search the internet")
    def search_internet(query: str) -> str:
        """
        Useful to search the internet about a given topic and return relevant results.
        Use this for general research about people, companies, or topics.
        """
        return SearchTools._perform_search(query)

    @tool("Search for news")
    def search_news(query: str) -> str:
        """
        Search for recent news articles about companies, people, or topics.
        Useful for finding recent developments and announcements.
        """
        news_query = f"{query} news recent"
        return SearchTools._perform_search(news_query)

    @tool("Search company information")
    def search_company_info(company_name: str) -> str:
        """
        Search for specific company information including recent news,
        financial performance, and business developments.
        """
        company_query = f"{company_name} company information recent news"
        return SearchTools._perform_search(company_query)

    @staticmethod
    def _perform_search(query: str) -> str:
        """Perform the actual search using Serper API"""
        try:
            top_result_to_return = 5
            url = "https://google.serper.dev/search"
            payload = json.dumps({"q": query})
            headers = {
                'X-API-KEY': os.environ.get('SERPER_API_KEY', ''),
                'content-type': 'application/json'
            }
            
            if not headers['X-API-KEY']:
                return "Error: SERPER_API_KEY not found in environment variables. Please set your Serper API key."
            
            response = requests.request("POST", url, headers=headers, data=payload)
            response.raise_for_status()
            
            # Check if there is an organic key
            if 'organic' not in response.json():
                return "Sorry, I couldn't find anything about that. There might be an issue with the search or API key."
            
            results = response.json()['organic']
            search_results = []
            
            for result in results[:top_result_to_return]:
                try:
                    search_results.append('\n'.join([
                        f"Title: {result['title']}",
                        f"Link: {result['link']}",
                        f"Snippet: {result['snippet']}",
                        "\n-----------------"
                    ]))
                except KeyError:
                    continue
            
            return '\n'.join(search_results) if search_results else "No relevant results found."
            
        except requests.exceptions.RequestException as e:
            return f"Search error: {str(e)}"
        except Exception as e:
            return f"Unexpected error during search: {str(e)}"