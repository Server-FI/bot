import discord
from discord.ext import commands
from datetime import datetime, timedelta
from boot import *
last_update = datetime.now()
last_update1 = datetime.now()
data=433#uload_data()
p1=0
i_biz={
    #"Номер":len(data["bizs"])+1,
    "Тип": None,
    "Постройка":None,
    "Место":None,
    "Владелец":None,
    "Налог":0,
    "Привлекательность":0,
    "Первоначальная прибыль":0,
    "Финальная прибыль": 0,
}
def setup1(bot):
    @bot.command()
    async def hel(ctx):
        embed = discord.Embed(
            title="Что именно вас интересует?",
            description="",
            color=discord.Colour.dark_red()
        )
        class MenuView(discord.ui.View):
            @discord.ui.button(label="Банк", style=discord.ButtonStyle.primary)
            async def button1(self, interaction: discord.Interaction, button: discord.ui.Button):
                await button.message.delete()
                await bank(ctx)
            @discord.ui.button(label="Магазин", style=discord.ButtonStyle.primary)
            async def button4(self, interaction: discord.Interaction, button: discord.ui.Button):
                await button.message.delete()
                await sh(ctx)
            @discord.ui.button(label="Прочее", style=discord.ButtonStyle.primary)
            async def button5(self, interaction: discord.Interaction, button: discord.ui.Button):
                await button.message.delete()
                other(ctx)
            @discord.ui.button(label="Выход", style=discord.ButtonStyle.danger)
            async def ex_button(self, interaction: discord.Interaction, button: discord.ui.Button):
                await button.message.delete()
        embed.add_field(name="Банк", value="", inline=False)
        embed.add_field(name="Магазин", value="", inline=False)
        embed.add_field(name="Прочее", value="", inline=False)
        view = MenuView()
        await ctx.send(embed=embed,view=view)
        await ctx.message.delete()
    @bot.command()
    async def bank(ctx):
        embed = discord.Embed(
            title="Банк",
            description="",
            color=discord.Colour.green()
        )
        class MenuView(discord.ui.View):
            @discord.ui.button(label="Назад", style=discord.ButtonStyle.primary)
            async def button(self, interaction: discord.Interaction, button: discord.ui.Button):
                await button.message.delete()
                await help(ctx)
            @discord.ui.button(label="Выход", style=discord.ButtonStyle.danger)
            async def exit_button(self, interaction: discord.Interaction, button: discord.ui.Button):
                await button.message.delete()
        embed.add_field(name="!balance", value="Ваш баланс", inline=True)
        view=MenuView()
        await ctx.send(embed=embed,view=view)
        await ctx.message.delete()
    @bot.command(help="Магазин")
    async def sh(ctx):
        embed = discord.Embed(
            title="Магазин",
            description="",
            color=discord.Colour.dark_blue()
        )
        class MenuView(discord.ui.View):
            @discord.ui.button(label="Назад", style=discord.ButtonStyle.primary)
            async def button(self, interaction: discord.Interaction, button: discord.ui.Button):
                await button.message.delete()
                await help(ctx)
            @discord.ui.button(label="Выход", style=discord.ButtonStyle.danger)
            async def exit_button(self, interaction: discord.Interaction, button: discord.ui.Button):
                await button.message.delete()
        embed.add_field(name="!buy <название предмета> <количество>", value="Купить предмет", inline=True)
        embed.add_field(name="!shop", value="Показывает вещи, которые вы можете купить", inline=True)
        view=MenuView()
        await ctx.send(embed=embed,view=view)
        await ctx.message.delete()
    @bot.command(help="Прочее")
    async def other(ctx):
        embed = discord.Embed(
            title="Прочее",
            description="",
            color=discord.Colour.blue()
        )
        class MenuView(discord.ui.View):
            @discord.ui.button(label="Назад", style=discord.ButtonStyle.primary)
            async def button(self, interaction: discord.Interaction, button: discord.ui.Button):
                await button.message.delete()
                await help(ctx)
            @discord.ui.button(label="Выход", style=discord.ButtonStyle.danger)
            async def exit_button(self, interaction: discord.Interaction, button: discord.ui.Button):
                await button.message.delete()
        embed.add_field(name="!s_house <номер>", value="Дома", inline=True)
        embed.add_field(name="!buy_house <номер>", value="Купить питомца", inline=True)
        view=MenuView()
        await ctx.send(embed=embed,view=view)
        await ctx.message.delete()