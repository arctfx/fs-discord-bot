import aiohttp
import discord
from discord.ext import commands
import logging
from dotenv import load_dotenv
import os


load_dotenv()
token = os.getenv('DISCORD_TOKEN')

handler = logging.FileHandler(filename='discord.log', encoding='utf-8', mode='w')
intents = discord.Intents.default()
intents.message_content = True
intents.members = True
# Manually add all needed intents

bot = commands.Bot(command_prefix='/', intents=intents)


@bot.event
async def on_ready():
    print("we are ready, {bot.user.name}!")


@bot.event
async def on_member_join(member):
    await member.send(f"Welcome to the Sofia University Racing server, {member.name}!")


# @bot.event
# async def on_message(message):

bot.run(token, log_handler=handler, log_level=logging.DEBUG)
