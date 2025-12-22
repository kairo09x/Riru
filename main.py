import asyncio
from pyrogram import Client, filters
import config
from call import riru_call
from dirr import dirr
from youtube import youtube_setup, get_audio_link

# 1. Sabse pehle folders setup aur cleaning
dirr()
youtube_setup()

bot = Client("RiruBot", api_id=config.API_ID, api_hash=config.API_HASH, bot_token=config.BOT_TOKEN)

@bot.on_message(filters.command("play"))
async def play_handler(client, message):
    query = " ".join(message.command[1:])
    if not query:
        return await message.reply("Gana likho! Example: /play Khairiyat")
    
    m = await message.reply("🔎 Searching...")
    try:
        link, title = await get_audio_link(query)
        await riru_call.join_call(message.chat.id, link)
        await m.edit(f"🎶 Playing: **{title}**")
    except Exception as e:
        await m.edit(f"Error: {e}")

async def run_bot():
    await bot.start()
    await riru_call.start()
    print("Riru Music is now live!")
    await asyncio.Event().wait()

if __name__ == "__main__":
    loop = asyncio.get_event_loop()
    loop.run_until_complete(run_bot())
