import discord
from discord.ext import commands
from discord.ext.commands import cooldown
import os
import random
from boot import *
from datetime import datetime, timedelta
def coms_bank(bot):
    @bot.command()
    async def staff(ctx):
        embed = discord.Embed(
            title="Состав банка",
            description="**Просьба не пытаться дописаться в личке! Все вопросы с ботом решаются на сервере!**",
            color=discord.Colour.brand_red(),
        )
        response=search_personal()
        for i in response:
            unit=ctx.guild.get_member(i[0])
            unit_status=None
            if str(unit.status)=="online":
                unit_status=":green_circle: В сети"
            elif str(unit.status)=="idle":
                unit_status=":crescent_moon: На перерыве"
            elif str(unit.status)=="offline":
                unit_status=":red_circle: Не в сети"
            elif str(unit.status)=="dnd":
                unit_status=':no_bell: Режим "не беспокоить"'
            else:
                unit_status="неизвестен"
            embed.add_field(name=f"Сотрудник: {unit.display_name}. Должность: {i[1]}. Статус: {unit_status}",value="",inline=False)
        await ctx.send(embed=embed)
    