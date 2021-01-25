import discord
from discord.ext import commands
import asyncio
import datetime 

class Commands(commands.Cog):
    def __init__(self, client):
        self.client = client
        self._last_member = None

    @commands.command()
    async def hello(self, ctx):
        await ctx.send("Kys")

    @commands.command()
    async def noeannet(self, ctx):
        await asyncio.sleep(10)
        await ctx.send("Kys")
    
    @commands.command()
    async def historie(self, ctx):
        await ctx.send("Dette er en fin historie: https://discordapp.com/channels/402845265595334656/402845526791290881/605152185973735424")
    
def setup(client):
    print("Started Commands")
    client.add_cog(Commands(client))