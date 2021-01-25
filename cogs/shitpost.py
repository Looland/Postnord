import discord, asyncio, random
from discord.ext import commands
from datetime import datetime, date, time


channel_id = "730476720674701354"

class Shitpost(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self._last_member = None
    

    
def setup(client):
    print("Started ShitPost")
    client.add_cog(Shitpost(client))