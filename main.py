import os
from telethon import TelegramClient, events
from telethon.sessions import StringSession

# --- Load ENV Variables ---
API_ID = int(os.getenv("API_ID"))
API_HASH = os.getenv("API_HASH")
SESSION_STRING = os.getenv("SESSION_STRING")  # StringSession, bukan file session
SOURCE_CHAT = int(os.getenv("SOURCE_CHAT"))
TARGET_CHAT = int(os.getenv("TARGET_CHAT"))
KEYWORDS = os.getenv("KEYWORDS", "").lower().split(",")

# --- Init client ---
client = TelegramClient(StringSession(SESSION_STRING), API_ID, API_HASH)

print("Starting Telegram AutoForwarder on Railway...")

@client.on(events.NewMessage(chats=SOURCE_CHAT))
async def forwarder(event):
    msg = event.message.message.lower()

    # If no keyword → forward semua
    if KEYWORDS == [""] or KEYWORDS == []:
        await client.send_message(TARGET_CHAT, event.message)
        return

    # Keyword filtering
    for kw in KEYWORDS:
        kw = kw.strip()
        if kw != "" and kw in msg:
            await client.send_message(TARGET_CHAT, event.message)
            break

async def main():
    print("Bot is now running. Forwarding messages...")

with client:
    client.loop.run_until_complete(main())
    client.run_until_disconnected()
