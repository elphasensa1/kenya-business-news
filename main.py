import feedparser

KEYWORDS = ["Kenya", "Nairobi", "Business", "Economy", "Finance", "Bank", "Investment"]

RSS_FEEDS = {
    "Google News - Kenya Business":
    "https://news.google.com/rss/search?q=Kenya+Business"
}

def is_relevant(title):
    return any(keyword.lower() in title.lower() for keyword in KEYWORDS)

def fetch_news():
    for source, url in RSS_FEEDS.items():
        print(f"\nSource: {source}")
        feed = feedparser.parse(url)

        for entry in feed.entries:
            if is_relevant(entry.title):
                print(f"\nTitle: {entry.title}")
                print(f"Link: {entry.link}")

if __name__ == "__main__":
    fetch_news()