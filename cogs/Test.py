import discord
from discord.ext import commands
import asyncio
import datetime 

class Test(commands.Cog):
    def __init__(self, client):
        self.client = client
        self._last_member = None

    @commands.command()
    async def embed(self, ctx):
        embed = discord.Embed(
            title = "Sporing",
            description = "Spor pakkene dine her",
            colour = discord.Colour.from_rgb(0, 159, 214)
        )

        embed.set_footer(text = "Contact Anders Kvanvig for help")
        embed.set_image(url = "https://i.imgur.com/qbk8QDY.jpg")
        embed.add_field(name = "Location", value = data["TrackingInformationResponse"]["shipments"][0]["statusText"]["estimatedTimeOfArrival"], inline = True)

        await ctx.send(embed=embed)
    
def setup(client):
    print("Started Test")
    client.add_cog(Test(client))