from pyrogram import Client, filters
from pytgcalls import PyTgCalls
from pytgcalls.types.input_stream import InputStream, InputAudioStream
import youtube_dl
import os

API_ID = 36549849  # apka API_ID
API_HASH = "ad1fc69799c0dcda94eec0d444e399ed"
BOT_TOKEN = "8055723339:AAEV59ZFb0zL_jMFnLANkxtPjn8p99AZRpw"

app = Client("music_bot", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN)
pytgcalls = PyTgCalls(app)

# Download function
def download_song(url):
    ydl_opts = {
        'format': 'bestaudio/best',
        'outtmpl': 'song.%(ext)s',
        'noplaylist': True,
    }
    with youtube_dl.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=True)
        return f"song.{info['ext']}"

# /play command
@app.on_message(filters.command("play") & filters.private)
def play_song(client, message):
    if len(message.command) < 2:
        message.reply("Please provide song name or link.")
        return

    query = " ".join(message.command[1:])
    message.reply(f"Downloading {query}...")
    try:
        file_path = download_song(query)
        message.reply("Playing song now...")
        # voice chat join + play
        # pytgcalls.join_group_call(...)
    except Exception as e:
        message.reply(f"Error: {e}")

# /stop command
@app.on_message(filters.command("stop") & filters.private)
def stop_song(client, message):
    # stop song in voice chat
    message.reply("Stopped the song.")
    # pytgcalls.leave_group_call(...)

app.run()
