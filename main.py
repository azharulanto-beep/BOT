import asyncio
from telethon import TelegramClient
from telethon.tl.functions.messages import ReportRequest
from telethon.errors import FloodWaitError

API_ID = 37331106
API_HASH = "1dbcca17155ef68801328963f3783243"
SESSION = "session"

REPORT_REASONS = {
    0: "Spam",
    1: "Violence",
    2: "Pornography",
    3: "Child Abuse",
    4: "Copyright",
    5: "Other"
}

async def report():
    client = TelegramClient(SESSION, API_ID, API_HASH)
    await client.start()

    print("✅ Login success")

    channel = input("Channel (@username): ")
    reason = int(input("Reason (0-5): "))
    message = input("Message: ")

    try:
        entity = await client.get_entity(channel)

        await client(ReportRequest(
            peer=entity,
            id=[reason],
            message=message or REPORT_REASONS.get(reason)
        ))

        print("🎯 Report sent!")

    except FloodWaitError as e:
        print(f"Wait {e.seconds}s")

    except Exception as e:
        print("Error:", e)

    await client.disconnect()

asyncio.run(report())
