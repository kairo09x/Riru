from pyrogram import Client
import config
from ..logging import LOGGER

assistants = []
clients = []

class Userbot(Client):
    def __init__(self):
        self.one = Client("VIPString1", config.API_ID, config.API_HASH, session_string=str(config.STRING1))

    async def start(self):
        LOGGER(__name__).info("Starting Assistant...")
        if config.STRING1:
            await self.one.start()
            clients.append(self.one)
            assistants.append(1)
            get_me = await self.one.get_me()
            self.one.id = get_me.id
            self.one.name = get_me.first_name
            LOGGER(__name__).info(f"Assistant Started as {self.one.name}")
