from pyrogram import filters
from call import riru_call
from sudo_utils import is_sudo, add_sudo, remove_sudo

# --- MUSIC COMMANDS ---

async def music_commands(bot):
    
    @bot.on_message(filters.command(["pause", "resume", "skip", "stop"]) & filters.group)
    async def controls(client, message):
        # Check if user is sudo or admin
        if not await is_sudo(message.from_user.id):
            return await message.reply("Sirf Sudo users hi ye control kar sakte hain!")

        cmd = message.command[0]
        chat_id = message.chat.id

        if cmd == "pause":
            await riru_call.pause_stream(chat_id)
            await message.reply("⏸ Stream Paused.")
        
        elif cmd == "resume":
            await riru_call.resume_stream(chat_id)
            await message.reply("▶️ Stream Resumed.")
        
        elif cmd == "stop":
            await riru_call.stop_stream(chat_id)
            await message.reply("⏹ Stream Stopped & Assistant Left.")
            
        elif cmd == "skip":
            # Skip ke liye aapko next song queue se nikalna hoga
            # Abhi ke liye hum sirf stop karke msg de rahe hain
            await riru_call.stop_stream(chat_id)
            await message.reply("⏭ Skipped (Abhi Queue system setup nahi hai).")

    # --- SUDO MANAGEMENT ---

    @bot.on_message(filters.command("addsudo") & filters.user(config.OWNER_ID))
    async def add_sudo_cmd(client, message):
        if not message.reply_to_message:
            return await message.reply("Kisi user ko reply karke command do!")
        
        user_id = message.reply_to_message.from_user.id
        await add_sudo(user_id)
        await message.reply(f"✅ User {user_id} ko Sudo bana diya gaya hai.")

    @bot.on_message(filters.command("rmsudo") & filters.user(config.OWNER_ID))
    async def rm_sudo_cmd(client, message):
        if not message.reply_to_message:
            return await message.reply("Kisi user ko reply karke command do!")
        
        user_id = message.reply_to_message.from_user.id
        await remove_sudo(user_id)
        await message.reply(f"❌ User {user_id} ko Sudo se hata diya gaya hai.")
