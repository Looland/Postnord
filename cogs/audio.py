import discord
from discord.ext import commands
from discord.utils import get
import os, youtube_dl, asyncio, json, random
from discord import FFmpegPCMAudio
from youtube_dl import YoutubeDL

class Audio(commands.Cog):
    def __init__(self,client):
        self.client = client

        file = open("./config/gta.json", 'r')
        self.gta = json.load(file)
        file.close()
    
    @commands.command(pass_context=True, aliases=["GTA", "Guess that anime"])
    async def join(self, ctx):
        global voice
        channel = ctx.message.author.voice.channel
        voice = get(self.client.voice_clients, guild=ctx.guild)
        gta_tmp = self.gta.copy()
        random.shuffle(gta_tmp)
        chosen_song = gta_tmp.pop()
        url = chosen_song["url"]

        if voice and voice.is_connected():
            await voice.move_to(channel)
        else:
            voice = await channel.connect()
            print(f"Postnord connected to {channel}\n",)

        message = await ctx.send(f"Ready?")
        
        await message.add_reaction(emoji = "✅")
        await message.add_reaction(emoji = "❌")

        def check(reaction, user):
            return user == ctx.message.author and str(reaction.emoji) in ('✅', '❌')

        try:
            reaction, user = await self.client.wait_for('reaction_add', check=check, timeout = 60)

            if str(reaction.emoji) == '✅':

                ydl_opts = {
                    'format': 'bestaudio/best',
                    'postprocessors': [{
                        'key': 'FFmpegExtractAudio',
                        'preferredcodec': 'mp3',
                        'preferredquality': '192',
                    }],
                }

                await message.edit(content = "Starting")
                with youtube_dl.YoutubeDL(ydl_opts) as ydl:
                    song_info = ydl.extract_info(url, download=False)

                voice.play(discord.FFmpegPCMAudio(song_info["formats"][0]["url"]))
                voice.source = discord.PCMVolumeTransformer(voice.source)
                voice.source.volume = 0.07

                print(chosen_song["name"])

                def check2(message):
                    return message.channel.id == 406426139813478400

                try:
                    while True:
                        msg = await self.client.wait_for('message', check=check2, timeout = 60)
                        print('"' + msg.content.lower() + '"')
                        print('"' + chosen_song["name"] + '"')
                        if msg.content.lower() == chosen_song["name"]:
                            await msg.channel.send("Correct")
                        else:
                            await msg.channel.send("Wrong")
                        break
                except asyncio.TimeoutError:
                    pass
                return
                            
            elif str(reaction.emoji) == '❌':
                await voice.disconnect()
                await message.delete()
        except asyncio.TimeoutError:
            return

    @commands.command(pass_context=True, aliases=["l", "forlat", "dc"])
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
        channel = ctx.message.author.voice.channel
        song_there = os.path.isfile("song.mp3")
        voice = get(self.client.voice_clients, guild=ctx.guild)

        if voice and voice.is_connected():
            await voice.move_to(channel)
        else:
            voice = await channel.connect()
            print(f"Postnord connected to {channel}\n",)

        try:
            if song_there:
                os.remove("song.mp3")
                print("Removed old song file")
        except PermissionError:
            print("Trying to delete song file, but it's being played")
            await ctx.send("ERROR: Music playing")
            return

        await ctx.send("Getting everything ready now", delete_after = 10)

        voice = get(self.client.voice_clients, guild=ctx.guild)

        ydl_opts = {
            'format': 'bestaudio/best',
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            }],
        }

        with youtube_dl.YoutubeDL(ydl_opts) as ydl:
            print("Downloading audio now\n")
            ydl.download([url])

        for file in os.listdir("./"):
            if file.endswith(".mp3"):
                name = file
                print(f"Renamed File: {file}\n")
                os.rename(file, "song.mp3")

        voice.play(discord.FFmpegPCMAudio("song.mp3"), after=lambda e: print("Song done!"))
        voice.source = discord.PCMVolumeTransformer(voice.source)
        voice.source.volume = 0.07

        nname = name.rsplit("-", 2)
        await ctx.send(f"Playing: {nname[0]}")
        print("playing\n")
    
    @commands.command()
    async def stream(self, ctx, url: str):

        ydl_opts = {
            'format': 'bestaudio/best',
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            }],
        }

        voice = get(self.client.voice_clients, guild=ctx.guild)

        with youtube_dl.YoutubeDL(ydl_opts) as ydl:
            song_info = ydl.extract_info(url, download=False)

        voice.play(discord.FFmpegPCMAudio(song_info["formats"][0]["url"]))
        voice.source = discord.PCMVolumeTransformer(voice.source)
        voice.source.volume = 0.07

def setup(client):
    print("Started Audio")
    client.add_cog(Audio(client))