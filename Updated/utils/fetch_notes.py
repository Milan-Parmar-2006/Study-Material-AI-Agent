from duckduckgo_search import DDGS

def fetch_notes(query, max_results=5):
    with DDGS() as ddgs:
        results = ddgs.text(query + " filetype:pdf", max_results=max_results)
        return [{"title": r["title"], "link": r["href"]} for r in results]