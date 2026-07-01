import discord
from discord.ext import commands
import os

# Configura o bot
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print(f'O bot {bot.user} está online!')

@bot.command()
async def pipoca(ctx):
    await ctx.send('Pipoca pronta! 🍿')

# O bot pega o token do ambiente do Railway
token = os.getenv('DISCORD_TOKEN')
bot.run(token)
