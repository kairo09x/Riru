from pyrogram import Client, filters
import config
from call import riru_call

# Main Bot Client
bot = Client(
    "RiruBot",
    api_id=config.API_ID,
    api_hash=config.API_HASH,
    bot_token=config.BOT_TOKEN
)

@bot.on_message(filters.command("start"))
async def start_cmd(client, message):
    await message.reply_text("Riru Music is Online! Use /play to start music.")

@bot.on_message(filters.command("play") & filters.group)
async def play_cmd(client, message):
    # Filhal hum ek dummy link test kar rahe hain
    # Baad mein yahan YouTube search logic add karenge
    await message.reply_text("Playing dummy track...")
    dummy_link = "http://docs.evostream.com/sample_content/assets/sintel1m720p.mp4"
    await riru_call.join_call(message.chat.id, dummy_link)

async def start_everything():
    print("Starting Riru Music Bot...")
    await bot.start()
    await riru_call.start()
    print("Bot and Assistant are now Online!")
    await asyncio.Event().wait() # Isse bot chalta rahega

if __name__ == "__main__":
    asyncio.get_event_loop().run_until_complete(start_everything())
