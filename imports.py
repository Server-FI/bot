import discord
from discord.ext import commands
from boot import *
import disnake
def house(bot):
    @bot.slash_command(name="buy_house", description="")
    async def buy_house(ctx,id:int):
        house=check_house(id)
        money=check_money(ctx.author.id,ctx.guild.id)[1]
        if money >= house[1]//1000 and house[0]==0:
            b_house(ctx.author.id,ctx.guild.id,id)
            await ctx.send(f"{ctx.author.mention}, вы успешно купили дом за {house[1]//1000} серебрянных.")
            minus_money(ctx.author.id,ctx.guild.id,house[1]//1000,None)
        elif money >= house[1] and house[0]!=0:
            await ctx.send(f"{ctx.author.mention}, данный дом уже куплен другим человеком.")
        else:
            await ctx.send(f"{ctx.author.mention}, недостаточно серебрянных для покупки домаа.")
    @bot.command(help="Показывает дома, которые можно купить")
    async def s_house(ctx):
        houses=search_house()
        embed = discord.Embed(
            title="Магазин домов",
            description="",
                color=discord.Colour.nitro_pink(),
            )
        k=0
        for house in houses:
            if house[3]//1000==1:
                embed.add_field(name=f'Дом №{house[0]}', value=f"Тип: {house[1]}\n Вместительность: {house[2]}\n Цена: {house[3]//1000} серебрянник <:w_silver:1371597775875084399>", inline=False)
            elif house[3]//1000>=2 and house[3]//1000<5:
                embed.add_field(name=f'Дом №{house[0]}', value=f"Тип: {house[1]}\n Вместительность: {house[2]}\n Цена: {house[3]//1000} серебрянника <:w_silver:1371597775875084399>", inline=False)
            else:
                embed.add_field(name=f'Дом №{house[0]}', value=f"Тип: {house[1]}\n Вместительность: {house[2]}\n Цена: {house[3]//1000} серебрянников <:w_silver:1371597775875084399>", inline=False)
            k+=1
        if k==0:
            embed.add_field(name="Сейчас нету домов на продажу", value="", inline=False)
        embed.add_field(
            name="",
            value="",
            inline=False,
        )
        embed.add_field(
            name="Чтобы купить дом, введите /buy_house <номер>",
            value="",
            inline=False,
        )
        await ctx.send(embed=embed)