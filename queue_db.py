# Ek dictionary jo chat_id ke hisaab se queue rakhegi
# { chat_id: [{"title": "song1", "link": "url1"}, {"title": "song2", "link": "url2"}] }
QUEUE = {}

async def add_to_queue(chat_id, title, link):
    if chat_id not in QUEUE:
        QUEUE[chat_id] = []
    QUEUE[chat_id].append({"title": title, "link": link})
    return len(QUEUE[chat_id])

async def get_queue(chat_id):
    if chat_id in QUEUE:
        return QUEUE[chat_id]
    return []

async def pop_queue(chat_id):
    if chat_id in QUEUE and len(QUEUE[chat_id]) > 0:
        return QUEUE[chat_id].pop(0)
    return None

async def clear_queue(chat_id):
    if chat_id in QUEUE:
        QUEUE[chat_id] = []
