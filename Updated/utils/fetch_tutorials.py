from duckduckgo_search import DDGS

def fetch_tutorials(query, max_results=5):
    with DDGS() as ddgs:
        results = ddgs.text(query + " tutorial OR blog OR notes", max_results=max_results)
        return [{"title": r["title"], "link": r["href"]} for r in results]