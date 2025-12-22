import os
from dotenv import load_dotenv

load_dotenv()

# Telegram API
API_ID = int(os.getenv("API_ID", "12345"))
API_HASH = os.getenv("API_HASH", "")
BOT_TOKEN = os.getenv("BOT_TOKEN", "")

# Database (Supabase)
SUPABASE_URL = os.getenv("SUPABASE_URL", "")
SUPABASE_SERVICE_ROLE_KEY = os.getenv("SUPABASE_SERVICE_ROLE_KEY", "")

# Bot Config
OWNER_ID = list(map(int, os.getenv("OWNER_ID", "12345678").split()))
LOG_GROUP_ID = int(os.getenv("LOG_GROUP_ID", "-10012345678"))
START_IMG_URL = os.getenv("START_IMG_URL", "https://telegra.ph/file/your_image.jpg")

# Assistant
STRING1 = os.getenv("STRING1", "")

# Music Config
SPOTIFY_CLIENT_ID = os.getenv("SPOTIFY_CLIENT_ID", None)
SPOTIFY_CLIENT_SECRET = os.getenv("SPOTIFY_CLIENT_SECRET", None)
