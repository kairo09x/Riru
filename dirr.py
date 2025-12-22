import os
import logging

def dirr():
    # Zaroori folders jo bot ko chahiye
    folders = ["downloads", "cache"]
    for folder in folders:
        if not os.path.exists(folder):
            os.mkdir(folder)
    
    # Faltu temp files delete karne ke liye
    for file in os.listdir():
        if file.endswith(".session") or file.endswith(".session-journal"):
            try:
                os.remove(file)
            except:
                pass
    logging.info("Folders created and cleanup done.")
