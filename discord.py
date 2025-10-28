import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="d!", intents=intents)

@bot.command()
async def daxter(ctx):
    await ctx.send("# DAXTER
    https://discord.gg/kFJFFRsY
    # DAXTER
    https://discord.gg/kFJFFRsY
    # DAXTER
    https://discord.gg/kFJFFRsY
    # DAXTER
    https://discord.gg/kFJFFRsY
    # DAXTER
    https://discord.gg/kFJFFRsY
    # DAXTER
    https://discord.gg/kFJFFRsY
    # DAXTER
    https://discord.gg/kFJFFRsY
    # DAXTER
    https://discord.gg/kFJFFRsY
    # DAXTER
    https://discord.gg/kFJFFRsY
    # DAXTER
    https://discord.gg/kFJFFRsY
    # DAXTER
    https://discord.gg/kFJFFRsY
    # DAXTER
    https://discord.gg/kFJFFRsY
    # DAXTER
    https://discord.gg/kFJFFRsY
    # DAXTER
    https://discord.gg/kFJFFRsY")
    
    @bot.command()
async def copypasta(ctx):
    await ctx.send(":x: Improper timeout due to an error with fetching your user data. Cancelled job. Sorry ;(")
    
    @bot.command()
async def nicktroll(ctx):
    await ctx.send("Nickname is changed from {name} to **{user:{name}}** for 3 minutes.")
    
    @bot.command()
async def emojispam(ctx):
    await ctx.send("Try to spam emojis.
    Fetching data.
    Done! Your emoji is being spammed.")
    
    @bot.command()
async def cooldown(ctx):
    await ctx.send("The Cooldown Status:
      :x: :checkmark:")
      
      @bot.command()
async def cooldownstatus(ctx):
    await ctx.timeout(":timeout: You are on cooldown")

print("Bot ready")

print("https://discord.com/oauth2/authorize?client_id=1432641006670577695&permissions=3970881882684663&integration_type=0&scope=bot")

bot.run("token")
