from duckduckgo_search import DDGS

def fetch_yt_videos(query, max_results=8):
    with DDGS() as ddgs:
        results = ddgs.videos(query + " site:youtube.com", max_results=max_results)
        return [{"title": r["title"], "link": r["content"]} for r in results]