import discord
import asyncio
import json
from config import *
from filters import has_banned_words
from battery import extract_battery

intents = discord.Intents.default()
client = discord.Client(intents=intents)

def load_sent():
    try:
        with open("sent.json", "r") as f:
            return set(json.load(f))
    except:
        return set()

def save_sent(data):
    with open("sent.json", "w") as f:
        json.dump(list(data), f)

sent_ids = load_sent()

async def send_offer(source, title, price, url, description, images, battery):
    channel = client.get_channel(CHANNEL_ID)
    if not channel:
        print("Nie znaleziono kanału, sprawdź CHANNEL_ID")
        return

    color_map = {
        "OLX": 0x0057FF,
        "VINTED": 0x6A1B9A,
        "ALLEGRO": 0xF2A900
    }

    battery_txt = f"{battery}%" if battery else "brak danych"

    embed = discord.Embed(
        title=f"[{source}] {title} | 🔋 {battery_txt} | {price} zł",
        url=url,
        description=description[:500],
        color=color_map.get(source, 0x000000)
    )

    if images:
        embed.set_image(url=images[0])

    await channel.send(embed=embed)

async def scanner_loop():
    await client.wait_until_ready()
    while True:
        print("Skanowanie...")
        await asyncio.sleep(SCAN_INTERVAL)

@client.event
async def on_ready():
    print(f"Zalogowano jako {client.user}")
    client.loop.create_task(scanner_loop())

if not DISCORD_TOKEN:
    print("ERROR: Brak tokena! Dodaj DISCORD_TOKEN w Railway.")
else:
    client.run(DISCORD_TOKEN)