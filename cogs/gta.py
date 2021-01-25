import discord, youtube_dl
from discord.ext import commands

class GuessThatAnime(commands.Cog):
    def __init__(self,client):
        self.client = client

        @commands.command(pass_context=True)
        async def join(ctx):
            channel = ctx.message.author.voice.voice_channel
            await client.join.voice_channel

def setup(client):
    print("Started GuessThatAnime")
    client.add_cog(GuessThatAnime(client))