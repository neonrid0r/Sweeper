import random

import discord
from discord.ext import commands
import logging
from dotenv import load_dotenv
import os

load_dotenv()
token = os.getenv("DISCORD_TOKEN")

handler = logging.FileHandler(filename='discord.log', encoding='utf-8', mode='w')
intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix='!!', intents=intents)

@bot.event
async def on_ready():
    print('Logged in as')
    print(bot.user.name)
    print(bot.user.id)

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return
    elif message.author.id == 1469827197266034981:
        await message.add_reaction("wilted_rose")



@bot.command()
async def roll(ctx, sanity, *, text: str):
    count, _, text = text.partition('c')
    size, _, offset = text.partition('b')
    try:
        ndice = int(count)
        coinpower = int(size)
        basepower = int(offset)
        sanity = int(sanity)
    except ValueError:
        raise commands.BadArgument(f"Invalid formatting. Ndice: {count} CoinPower: {size} BasePower: {offset} Sanity: {sanity}")
    return await _roll(ctx, ndice, coinpower, basepower, sanity)

async def _roll(ctx, ndice, coinpower, basepower, sanity):
    rolls=[]
    dice_sum=basepower
    for _ in range(ndice):
        rand = random.Random()
        if rand.random() < 0.5+(sanity/100):
            rolls.insert(_,"Heads")
            dice_sum+=coinpower
        else:
            rolls.insert(_,"Tails")
    embed = discord.Embed(title=f"Roll for {ndice}, {coinpower} coin power coins at {basepower} base power at {sanity} sanity.", color=discord.Color.green())
    embed.description = '\n'.join((f'#{_}: **{rolled}**' for i, rolled in enumerate(rolls)))
    embed.add_field(name='Sum:', value=f'Total: {dice_sum}')
    await ctx.send(embed=embed)

bot.run(token, log_handler=handler, log_level=logging.DEBUG)
