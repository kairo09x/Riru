import json
import os
import yt_dlp

YOUTUBE_DATA = {
    "access_token": "YOUR_TOKEN", # Aapka token
    "refresh_token": "YOUR_REFRESH_TOKEN",
}

def youtube_setup():
    if not os.getenv("TOKEN_DATA"):
        os.environ["TOKEN_DATA"] = json.dumps(YOUTUBE_DATA)

# Ye function gaana search karke uska audio link dega
async def get_audio_link(query):
    ydl_opts = {"format": "bestaudio/best", "quiet": True}
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(f"ytsearch:{query}", download=False)['entries'][0]
        return info['url'], info['title']
