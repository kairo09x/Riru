import asyncio
from pyrogram import Client
from pytgcalls import PyTgCalls
from pytgcalls.types import MediaStream
from pytgcalls.exceptions import NoActiveGroupCall
import config

class Call:
    def __init__(self):
        # Assistant Client Setup
        self.userbot = Client(
            name="RiruAssistant",
            api_id=config.API_ID,
            api_hash=config.API_HASH,
            session_string=str(config.STRING1),
        )
        self.call = PyTgCalls(self.userbot)

    async def start(self):
        await self.userbot.start()
        await self.call.start()

    async def join_call(self, chat_id, link):
        try:
            await self.call.join_group_call(
                chat_id,
                MediaStream(link)
            )
        except NoActiveGroupCall:
            # Agar VC on nahi hai toh error message ya logic yahan dalen
            raise Exception("Please start the Video Chat first!")
        except Exception as e:
            print(f"Error joining call: {e}")

    async def stop_stream(self, chat_id):
        try:
            await self.call.leave_group_call(chat_id)
        except:
            pass

    async def pause_stream(self, chat_id):
        await self.call.pause_stream(chat_id)

    async def resume_stream(self, chat_id):
        await self.call.resume_stream(chat_id)

# Initialize the instance
riru_call = Call()
