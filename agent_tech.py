from datetime import date
import feedparser
from google import genai

BRAND =  "A small tech essentials brand"
FEEDS = [
    "https://techcrunch.com/feed/",
    "https://www.theverge.com/rss/index.xml",
    "https://feeds.arstechnica.com/arstechnica/index",
    "https://www.wired.com/feed/rss",
    "https://www.engadget.com/rss.xml",
]

stories = ""
for url in FEEDS:
    feed = feedparser.parse(url)
    print(f"{url : <55} {len(feed.entries)} articles")
    for entry in feed.entries[:5]:
        stories += f"Title: {entry.title}\n Link: {entry.link}\n\n"

prompt = f"""Write a daily tech trends digest for {BRAND}.
Pick the 5 most useful stories below.
Give exactly 5 bullets, each with: what happened, the source link
copied exactly, and one post idea.
You must write all 5 bullets before stopping.
Each link must be the one listed directly under that story's title.

{stories}"""

client = genai.Client()
reply = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=prompt,
)
digest = reply.text

print(digest)

filename = f"digest-{date.today()}.md"
with open(filename, "w", encoding="utf-8") as f:
    f.write(digest)
print("Saved to", filename)