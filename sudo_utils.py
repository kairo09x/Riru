from supabase_db import supabase
import config

# Owner aur Sudoers ki list merge karke check karne ke liye
async def is_sudo(user_id: int):
    # Pehle check karo agar user Owner hai (config.py se)
    if user_id in config.OWNER_ID:
        return True
    
    # Phir Database (Supabase) mein check karo
    res = supabase.table("sudoers").select("user_id").eq("user_id", user_id).execute()
    return len(res.data) > 0

async def add_sudo(user_id: int):
    supabase.table("sudoers").upsert({"user_id": user_id}).execute()

async def remove_sudo(user_id: int):
    supabase.table("sudoers").delete().eq("user_id", user_id).execute()
