from discord.ext import commands
import asyncio, json, urllib.request, discord, os
from jsonhelper import getJson

class Tracking(commands.Cog):
    def __init__(self, client):
        self.client = client

    @commands.command(aliases=["t", "track"])
    async def tracking(self, ctx, package_id):

        conf = getJson("./config.json")

        postnord_api = conf["postnord_api"]

        url = 'https://api2.postnord.com/rest/shipment/v2/trackandtrace/findByIdentifier.json?apikey={}&id={}&locale=en'.format(postnord_api, package_id)
        json_obj = urllib.request.urlopen(url).read() 

        data = json.loads(json_obj)

        try:
            dictStatusText = data["TrackingInformationResponse"]["shipments"][0]["statusText"]
        except:
            await ctx.send('"I like big butts" - Morten Dalen 22.07.20 00:11')
            return

        if "estimatedTimeOfArrival" in dictStatusText:
            print("The package is in transit")

            embed_active = discord.Embed(
            title = "Sporing",
            description = "Spor pakkene dine her",
            colour = discord.Colour.from_rgb(0, 159, 214) 
            )

            embed_active.set_footer(text = "For support contact Anders Kvanvig.")
            embed_active.set_image(url = "https://i.imgur.com/qbk8QDY.jpg")
            #embed_active.add_field(name = "Status", value = data["TrackingInformationResponse"]["shipments"][0]["status"], inline = True)
            embed_active.add_field(name = "Status", value = data["TrackingInformationResponse"]["shipments"][0]["statusText"]["body"], inline = True)
            embed_active.add_field(name = "Delivery date", value = data["TrackingInformationResponse"]["shipments"][0]["statusText"]["estimatedTimeOfArrival"], inline = True)
            embed_active.add_field(name = "Last status", value = data["TrackingInformationResponse"]["shipments"][0]["items"][0]["events"][-1]["eventDescription"], inline = True)
            embed_active.add_field(name = "Last location", value = data["TrackingInformationResponse"]["shipments"][0]["items"][0]["events"][-1]["location"]["city"], inline = True)

            await ctx.send(embed=embed_active)

        else:
            print("the package has arrived")

            embed_active = discord.Embed(
            title = "Tracking",
            description = "Track your packages",
            colour = discord.Colour.from_rgb(0, 159, 214) 
            )

            embed_active.set_footer(text = "For support contact Anders Kvanvig.")
            embed_active.set_image(url = "https://i.imgur.com/qbk8QDY.jpg")
            #embed_active.add_field(name = "Status", value = data["TrackingInformationResponse"]["shipments"][0]["statusText"]["body"], inline = True)
            embed_active.add_field(name = "Status", value = data["TrackingInformationResponse"]["shipments"][0]["status"], inline = True)
            embed_active.add_field(name = "Delivery date", value = data["TrackingInformationResponse"]["shipments"][0]["statusText"]["body"], inline = False)
            embed_active.add_field(name = "What", value = data["TrackingInformationResponse"]["shipments"][0]["statusText"]["header"], inline = False)
            #embed_active.add_field(name = "Last status", value = data["TrackingInformationResponse"]["shipments"][0]["items"][0]["events"][-1]["eventDescription"], inline = True)
            #embed_active.add_field(name = "Last location", value = data["TrackingInformationResponse"]["shipments"][0]["items"][0]["events"][-1]["location"]["city"], inline = True)

            await ctx.send(embed=embed_active)

def setup(client):
    print("Started Tracking")
    client.add_cog(Tracking(client))