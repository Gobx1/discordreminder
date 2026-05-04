import discord
from discord import app_commands
import asyncio
import re

TOKEN = "1500785641921708062"

intents = discord.Intents.default()
client = discord.Client(intents=intents)
tree = app_commands.CommandTree(client)

# Convert "10s", "5m", "1h" → seconds
def parse_time(time_str):
    match = re.match(r"(\d+)(s|m|h)", time_str)
    if not match:
        return None

    value, unit = match.groups()
    value = int(value)

    if unit == "s":
        return value
    elif unit == "m":
        return value * 60
    elif unit == "h":
        return value * 3600

@tree.command(name="remind", description="Set a reminder")
@app_commands.describe(time="e.g. 10s, 5m, 1h", message="What to remind you")
async def remind(interaction: discord.Interaction, time: str, message: str):
    delay = parse_time(time)

    if delay is None:
        await interaction.response.send_message(
            "❌ Invalid format. Use 10s, 5m, or 1h",
            ephemeral=True
        )
        return

    await interaction.response.send_message(f"⏰ Reminder set for {time}")

    await asyncio.sleep(delay)

    await interaction.channel.send(
        f"{interaction.user.mention} ⏰ Reminder: {message}"
    )

@client.event
async def on_ready():
    await tree.sync()  # registers slash commands
    print(f"Logged in as {client.user}")

client.run(TOKEN)