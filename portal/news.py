import feedparser

FEEDS = {
    "news": "https://news.google.com/rss?hl=en-IN&gl=IN&ceid=IN:en",
    "trends": "https://trends.google.com/trending/rss?geo=IN",
}

def get_feed(url, limit=6):
    try:
        parsed = feedparser.parse(url)
        items = []
        for entry in parsed.entries[:limit]:
            items.append({
                "title": entry.get("title", "Untitled"),
                "link": entry.get("link", "#"),
                "published": entry.get("published", ""),
                "summary": entry.get("summary", ""),
            })
        return items
    except Exception:
        return []
