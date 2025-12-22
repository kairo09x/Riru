import asyncio
import uvloop
from pyrogram import Client, idle
from pyrogram.types import BotCommand, BotCommandScopeAllPrivateChats, BotCommandScopeAllGroupChats
import config
from ..logging import LOGGER

uvloop.install()

class VIPBot(Client):
    def __init__(self):
        super().__init__(
            "VIPMUSIC",
            api_id=config.API_ID,
            api_hash=config.API_HASH,
            bot_token=config.BOT_TOKEN,
        )

    async def start(self):
        await super().start()
        get_me = await self.get_me()
        self.username = get_me.username
        self.id = get_me.id
        self.name = f"{get_me.first_name} {get_me.last_name or ''}"
        
        # Setting Lite Commands
        await self.set_bot_commands(
            [BotCommand("start", "Start Bot"), BotCommand("help", "Help Menu")],
            scope=BotCommandScopeAllPrivateChats()
        )
        await self.set_bot_commands(
            [
                BotCommand("play", "Play Music"),
                BotCommand("skip", "Skip Track"),
                BotCommand("stop", "Stop Music"),
                BotCommand("pause", "Pause Music"),
                BotCommand("resume", "Resume Music")
            ],
            scope=BotCommandScopeAllGroupChats()
        )
        LOGGER(__name__).info(f"MusicBot Started as {self.name}")
