import requests

# 🔑 Replace with your own YouTube Data API v3 key
API_KEY = "YOUR_API_KEY"
REGION = "US"

# Mapping of niches to YouTube category IDs
CATEGORIES = {
    "film_animation": 1,   # Bedtime stories, animations, short films
    "entertainment": 24,   # Kids content, fun videos
    "education": 27        # Learning, storytelling
}

def get_trending_videos(niche):
    category_id = CATEGORIES.get(niche.lower())
    if not category_id:
        print(f"Niche '{niche}' not found. Available: {list(CATEGORIES.keys())}")
        return

    url = "https://www.googleapis.com/youtube/v3/videos"
    params = {
        "part": "snippet",
        "chart": "mostPopular",
        "regionCode": REGION,
        "videoCategoryId": category_id,
        "maxResults": 10,
        "key": API_KEY
    }

    response = requests.get(url, params=params).json()

    print(f"\n📺 Trending videos for niche: {niche.title()}")
    print("=" * 60)
    for video in response.get("items", []):
        title = video["snippet"]["title"]
        tags = video["snippet"].get("tags", [])
        print(f"Title: {title}")
        print(f"Tags: {tags}")
        print("-" * 40)

if __name__ == "__main__":
    # Fetch bedtime-story-related categories
    get_trending_videos("film_animation")
    get_trending_videos("entertainment")
    get_trending_videos("education")
