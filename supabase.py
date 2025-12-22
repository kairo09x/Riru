from supabase import create_client, Client
import config
from ..logging import LOGGER

if not config.SUPABASE_URL or not config.SUPABASE_SERVICE_ROLE_KEY:
    LOGGER(__name__).error("Supabase credentials missing in config!")
    supabase = None
else:
    supabase: Client = create_client(config.SUPABASE_URL, config.SUPABASE_SERVICE_ROLE_KEY)
    LOGGER(__name__).info("Connected to Supabase Database.")

async def get_sudoers():
    if not supabase: return []
    res = supabase.table("sudoers").select("user_id").execute()
    return [row['user_id'] for row in res.data]

async def add_sudo(user_id: int):
    if not supabase: return
    supabase.table("sudoers").upsert({"user_id": user_id}).execute()
