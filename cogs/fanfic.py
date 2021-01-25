from discord.ext import commands
from discord.utils import get
import random, discord, json, asyncio

class Fanfic(commands.Cog):
    def __init__(self, client):
        self.client = client

    @commands.command()
    async def Fanfic(self, ctx):
        message=messag

def setup(client):
    print("Started Fanfic")
    client.add_cog(Fanfic(client))