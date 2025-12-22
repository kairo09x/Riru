from queue_db import pop_queue

# ... baki purana code ...

    async def start(self):
        await self.userbot.start()
        await self.call.start()

        # Ye decorator check karega jab gana khatam ho
        @self.call.on_stream_end()
        async def stream_end_handler(_, update):
            chat_id = update.chat_id
            await self.play_next(chat_id)

    async def play_next(self, chat_id):
        next_song = await pop_queue(chat_id)
        if next_song:
            link = next_song["link"]
            try:
                await self.call.change_stream(
                    chat_id,
                    MediaStream(link)
                )
                # Yahan aap bot se "Now Playing" message bhi bhejwa sakte hain
            except Exception as e:
                print(f"Error in play_next: {e}")
        else:
            await self.stop_stream(chat_id)
