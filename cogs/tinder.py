from discord.ext import commands
from discord.utils import get
import random, discord, json, asyncio

class Tinder(commands.Cog):
    def __init__(self, client):
        self.client = client

        file = open("./config/waifu.json", 'r')
        self.waifu = json.load(file)
        file.close()

    @commands.command()
    async def tinder(self, ctx):

        waifus_tmp = self.waifu.copy()

        random.shuffle(waifus_tmp)

        while len(waifus_tmp) > 0:
            chosen_profile = waifus_tmp.pop()

            embed_tinder = discord.Embed(
                title = chosen_profile["name"],
                colour = discord.Colour.from_rgb(254, 60, 114) 
            )

            embed_tinder.set_author(name = "Tinder",icon_url = "https://cdn2.iconfinder.com/data/icons/social-media-icons-23/800/tinder-512.png", url="http://tut.no/")
            embed_tinder.set_image(url = chosen_profile["image"])
            embed_tinder.add_field(name = "City", value = chosen_profile["city"], inline=True)
            embed_tinder.add_field(name = "Occupation", value = chosen_profile["occupation"], inline=True)
            embed_tinder.add_field(name = "Bio", value = chosen_profile["bio"], inline=False)
            embed_tinder.set_footer(text = ctx.author.name)

            respons = chosen_profile["Responses"]

            message = await ctx.send(embed=embed_tinder)

            await message.add_reaction(emoji = "⬅️")
            await message.add_reaction(emoji = "💖")
            await message.add_reaction(emoji = "➡️")

            def check(reaction, user):
                return user == ctx.message.author and str(reaction.emoji) in ('⬅️', '💖', '➡️')

            try:
                reaction, user = await self.client.wait_for('reaction_add', check=check, timeout = 60)

                dm = await user.create_dm()

                waifu_name = chosen_profile["name"]

                if str(reaction.emoji) == '💖':
                    await dm.send ("You matched with {}. Send her a message before it is too late".format(waifu_name), embed=embed_tinder,)

                    def check2(message):
                        return message.channel == dm

                    try:
                        while True:
                            await self.client.wait_for('message', check=check2, timeout = 20)

                            embed_response = discord.Embed(
                                colour = discord.Colour.from_rgb(254, 60, 114) 
                            )

                            embed_response.add_field(name = "Response", value=random.choice(respons), inline=False)
                            embed_response.set_author(name = chosen_profile["name"], icon_url = chosen_profile["image"], url="http://tut.no/")

                            await dm.send(embed=embed_response)

                    except asyncio.TimeoutError:
                        pass
                    break
                elif str(reaction.emoji) == '➡️':
                    await message.delete()
                elif str(reaction.emoji) == '⬅️':
                    await message.delete()
            except asyncio.TimeoutError:
                break
                
            print(reaction)
            print(user)
            print(len(waifus_tmp))

        horny = discord.utils.get(ctx.guild.roles, name="Horny")
        user = ctx.message.author
        if len(waifus_tmp) == 0:
            await ctx.send("https://cdn.discordapp.com/attachments/406426139813478400/769994658415378492/EVOQm1tUUAUqalV.png", delete_after=120)
            await user.add_roles(horny)
            await asyncio.sleep(300)
            await user.remove_roles(horny)
        print("Tom for Tinder profiler")


def setup(client):
    print("Started Tinder")
    client.add_cog(Tinder(client))