from fastapi import FastAPI
from store import save_mentions
from fetchers import twitter, facebook_instagram
from database import init_db
import asyncio

app = FastAPI()

# Initialize DB
init_db()

@app.get("/health")
async def health_check():
    return {"status": "ok"}

@app.get("/mentions")
async def get_mentions():
    return []

# Background task to periodically fetch mentions
async def background_fetcher():
    while True:
        twitter_mentions = twitter.fetch_twitter_mentions()
        save_mentions(twitter_mentions)

        fb_mentions = facebook_instagram.fetch_instagram_mentions()
        save_mentions(fb_mentions)

        await asyncio.sleep(60)

@app.on_event("startup")
async def startup_event():
    asyncio.create_task(background_fetcher())
