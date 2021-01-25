import discord
from discord.ext import commands
import asyncio
import os
from jsonhelper import getJson
from datetime import date, time, datetime

startup_extensions = ["cogs.commands", "cogs.audio", "cogs.tracking", "cogs.shitpost", "cogs.tinder"]

print(discord.__version__)

#
# Yes
#

class MyClient(commands.Bot):

    async def on_ready(self):
        now = datetime.now()
        current_time = time(now.hour, now.minute)
        today = date.today()
        dag = datetime.combine(today, current_time)
        print('Logged on as {0}!'.format(self.user))
        print(dag)

    async def on_command_error(self, ctx, error):
        if isinstance(error, commands.CommandNotFound):
            print(error)
            await ctx.send("\'{}\' is not a command buttfuck".format(ctx.invoked_with), delete_after=60)
        else:
            print(error)

#
#No
#

conf = getJson("./config.json")

client = MyClient(command_prefix = conf["prefix"], case_insensitive=True)

for extension in startup_extensions:
   client.load_extension(extension)

client.run(conf['token'])