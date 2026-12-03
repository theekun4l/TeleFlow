from telethon import TelegramClient,events
from config import API_ID, API_HASH
from automation.away_mode import get_away_message

client = TelegramClient("teleflow_session", API_ID, API_HASH)


async def connect_telegram():
    await client.start()
    print("Telegram connected successfully!")

replied_user = set()

@client.on(events.NewMessage(incoming=True))
async def message_handler(event):
    global replied_user

    sender = await event.get_sender()

    print("Name:", sender.first_name)
    print("Username:", sender.username)
    print("Message:", event.raw_text)
    print("----------------------")

    message = get_away_message()
    
    if message:
        if message and sender.id not in replied_user:
            await event.reply(message)
            replied_user.add(sender.id)