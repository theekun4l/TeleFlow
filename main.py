import asyncio
from telegram.api import connect_telegram, client



async def main():
    await connect_telegram()

    await client.run_until_disconnected()


asyncio.run(main())