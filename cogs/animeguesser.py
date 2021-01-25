import discord
from discord.ext import commands
from discord.utils import get
import os

class Animeguesser(commands.Cog):
    def __init__(self,client):
        self.client = client

    @commands.command(pass_context=True, aliases=["GTA", "Guess that anime"])
    async def join(self, ctx):
        global voice
        channel = ctx.message.author.voice.channel
        voice = get(self.client.voice_clients, guild=ctx.guild)

        if voice and voice.is_connected():
            await voice.move_to(channel)
        else:
            voice = await channel.connect()
            print(f"Postnord connected to {channel}\n",)

        await ctx.send(f"Ready? Y/N")

        if 

    @commands.command(pass_context=True, aliases=["l", "forlat"])
    async def leave(self, ctx):
        channel = ctx.message.author.voice.channel
        voice = get(self.client.voice_clients, guild=ctx.guild)

        if voice and voice.is_connected():
            await voice.disconnect()
            print(f"Left {channel}")
            await ctx.send(f"Bye fuckbois", delete_after=10)
        else:
            print("Bot told to leave but was not in channel")
            await ctx.send("I'm not in a channel cuckhead", delete_after=10)
    
    @commands.command(pass_context=True, aliases=["p"])
    async def play(self, ctx, url: str):
        song_there = os.path.isfile("song.mp3")

        try:
            if song_there:
                os.remove("song.mp3")
                print("Removed old song")
        except PermissionError:
            print("Trying to remove song file, but is currently playing")
            await ctx.send("ERROR")
            return

        await ctx.send("Yes")

        voice = get(self.client.voice_clients, guild=ctx.guild)

        ydl_opts = {
            "format": "bestaudio/best",
            "postprocessors": [{
                    "key": "FFmpegExtractAudio",
                    "preferredcodec" : "mp3",
                    "preferredquality": "192",
            }] ,
        }
        

def setup(client):
    print("Started Anime Guesser Quiz")
    client.add_cog(Animeguesser(client))