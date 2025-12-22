import asyncio
from pyrogram import Client
import config
from call import riru_call
from commands import music_commands  # Import commands

bot = Client("RiruBot", api_id=config.API_ID, api_hash=config.API_HASH, bot_token=config.BOT_TOKEN)

async def start_riru():
    await bot.start()
    await riru_call.start()
    
    # Saare commands load karo
    await music_commands(bot)
    
    print("Riru Music is now Online with Sudo & Controls!")
    await asyncio.Event().wait()

if __name__ == "__main__":
    asyncio.get_event_loop().run_until_complete(start_riru())
