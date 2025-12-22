import socket
import time
import heroku3
from pyrogram import filters
import config
from .logging import LOGGER

SUDOERS = filters.user()
HAPP = None
_boot_ = time.time()

def is_heroku():
    return "heroku" in socket.getfqdn()

def dbb():
    global db
    db = {}
    LOGGER(__name__).info(f"Local Database Initialized.")

def sudo():
    global SUDOERS
    OWNER = config.OWNER_ID
    # Direct adding owners to sudoers (Supabase integration next step mein)
    for user_id in OWNER:
        SUDOERS.add(user_id)
    LOGGER(__name__).info(f"Sudoers Loaded.")

def heroku():
    global HAPP
    if is_heroku():
        if config.HEROKU_API_KEY and config.HEROKU_APP_NAME:
            try:
                Heroku = heroku3.from_key(config.HEROKU_API_KEY)
                HAPP = Heroku.app(config.HEROKU_APP_NAME)
                LOGGER(__name__).info(f"Heroku App Configured")
            except Exception as e:
                LOGGER(__name__).warning(f"Heroku Error: {e}")
