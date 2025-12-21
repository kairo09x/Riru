import os
import asyncio
import subprocess

from pyrogram import Client, filters
from pyrogram.types import Message

from pytgcalls import PyTgCalls
from pytgcalls.types.input_stream import AudioPiped
from pytgcalls.types.input_stream.quality import HighQualityAudio

# ================= CONFIG ================= #

API_ID = 123456
API_HASH = "YOUR_API_HASH"
BOT_TOKEN = "YOUR_BOT_TOKEN"
STRING_SESSION = "YOUR_STRING_SESSION"

# ========================================= #

bot = Client(
    "music_bot",
    api_id=API_ID,
    api_hash=API_HASH,
    bot_token=BOT_TOKEN,
)

assistant = Client(
    "assistant",
    api_id=API_ID,
    api_hash=API_HASH,
    session_string=STRING_SESSION,
)

pytgcalls = PyTgCalls(assistant)

DOWNLOAD_DIR = "downloads"
os.makedirs(DOWNLOAD_DIR, exist_ok=True)

# ================= UTILITIES ================= #

def download_audio(query: str) -> str:
    output_file = f"{DOWNLOAD_DIR}/audio.mp3"
    cmd = [
        "yt-dlp",
        "-x",
        "--audio-format",
        "mp3",
        "-o",
        output_file,
        query,
    ]
    subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return output_file

# ================= COMMANDS ================= #

@bot.on_message(filters.command("start"))
async def start(_, message: Message):
    await message.reply_text(
        "🎵 **Telegram Music Bot**\n\n"
        "Commands:\n"
        "`/play <song name or link>` - Play music in VC\n"
        "`/stop` - Stop music & leave VC"
    )

@bot.on_message(filters.command("play"))
async def play(_, message: Message):
    if len(message.command) < 2:
        return await message.reply("❌ Usage: `/play song name or link`")

    chat_id = message.chat.id
    query = " ".join(message.command[1:])

    await message.reply("🔍 Searching & downloading...")

    audio_file = download_audio(query)

    try:
        await pytgcalls.join_group_call(
            chat_id,
            AudioPiped(
                audio_file,
                HighQualityAudio(),
            ),
        )
        await message.reply("▶️ **Now Playing!**")
    except Exception as e:
        await message.reply(f"❌ Error: `{e}`")

@bot.on_message(filters.command("stop"))
async def stop(_, message: Message):
    chat_id = message.chat.id
    try:
        await pytgcalls.leave_group_call(chat_id)
        await message.reply("⏹ **Playback stopped**")
    except:
        await message.reply("❌ Nothing is playing")

# ================= START ================= #

async def main():
    await bot.start()
    await assistant.start()
    await pytgcalls.start()
    print("🎵 Music Bot Started")
    await asyncio.Event().wait()

asyncio.run(main())
