import discord
from discord.ext import commands
from discord.ext.commands import cooldown
import os
import random
from boot import *
from datetime import datetime, timedelta
import disnake
async def c_rep(ctx):
    user=search_reputation(ctx.author.id)
    if user == 0:
        return "Неизвестен"
    elif user > 0 and user <= 25:
        return "Малоизвестный"
    elif 25 < user <=50:
        return "Известный в узких кругах"
    elif 50 < user <=75:
        return "Известный среди некоторых"
    elif 75 < user <=100:
        return "Известный хороший человек"
    elif 100 < user:
        return "Очень известный хороший человек"
    elif -25 <= user <= 0:
        return "Плохой человек"
    elif user < -25:
        return "Очень плохой человек"
async def a_rep(member:discord.Member):
    user = search_reputation(member.id)
    if user == 0:
        return "Неизвестен"
    elif user > 0 and user <= 25:
        return "Малоизвестный"
    elif 25 < user <=50:
        return "Известный в узких кругах"
    elif 50 < user <=75:
        return "Известный среди некоторых"
    elif 75 < user <=100:
        return "Известный хороший человек"
    elif 100 < user:
        return "Очень известный хороший человек"
    elif -25 <= user <= 0:
        return "Плохой человек"
    elif user < -25:
        return "Очень плохой человек"
def setup(bot):
    @bot.command(help="Отобразить ваш баланс")
    async def balance(ctx):
        money=check_money(ctx.author.id,ctx.guild.id)
        await ctx.send(f"{ctx.author.mention}, ваш баланс: {money[0]} бронзовых монет <:w_bronza:1371593303883251812>\n {money[1]} серебрянных монет <:w_silver:1371597775875084399>")
    @bot.command(help="Показать список предметов")
    async def items(ctx):
        embed = discord.Embed(
            title="Инвентарь",
            description="",
            color=discord.Colour.dark_teal(),
        )
        inv=search_items(ctx.author.id,ctx.guild.id)
        if inv==None:
            embed.add_field(name="Инвентарь пустой", value="", inline=False)
        else:
            for items in inv.split(" "):
                item=items.split(":")
                if len(item[1])==2:
                    embed.add_field(name=item[0].strip(), value=f"Количество: {item[1].strip()[0]}", inline=False)
                else:
                    embed.add_field(name=item[0].strip(), value=f"Количество: {item[1].strip()[0:len(item[1])-1]}", inline=False)
        await ctx.channel.send(embed=embed)

    @bot.command(help="Показывает вещи, которые вы можете купить")
    async def shop(ctx):
        mag=search_magazin()
        embed = discord.Embed(
            title="Магазин",
            description="",
            color=discord.Colour.gold(),
        )
        for item, count, price in mag[0],mag[1],mag[2]:
            if price>=1000 and count!=0:
                if price//1000==1:
                    embed.add_field(name=item, value=f"Количество: {count}\nЦена: {price} серебрянник <:w_silver:1371597775875084399>", inline=False)
                elif price//1000>=2 and price//1000<5:
                    embed.add_field(name=item, value=f"Количество: {count}\nЦена: {price} серебрянника <:w_silver:1371597775875084399>", inline=False)
                else:
                    embed.add_field(name=item, value=f"Количество: {count}\nЦена: {price} серебрянников <:w_silver:1371597775875084399>", inline=False)
            elif price<1000 and count!=0:
                embed.add_field(name=item, value=f"Количество: {count}\nЦена: {price} бронзовых <:w_bronza:1371593303883251812>", inline=False)
        embed.add_field(
            name="",
            value="",
           inline=False,
        )
        embed.add_field(
            name="Чтобы купить предмет, введите /buy <номер нужного предмета>",
            value="",
            inline=False,
        )
        await ctx.send(embed=embed)
    
    @bot.command(help="Купить предмет")
    async def buy(ctx, item_name: str, item_count: int):
        balance=check_money(ctx.author.id,ctx.guild.id)
        item=search_item(item_name)
        if item[0]<item_count and item!=None:
            await ctx.send(f"{ctx.author.mention}, Вы не можете купить больше доступного количества")
        elif item[0]>=item_count and item!=None:
            if balance[1] >= item[1]//1000*item_count and item[1]>=1000 and item[1]//1000*item_count==1:
                    add_item(ctx.author.id,ctx.guild.id,item_name,item_count)
                    minus_money(ctx.author.id,ctx.guild.id,item[1],item_count)
                    minus_item(item_name,item_count)
                    await ctx.send(f"{ctx.author.mention}, вы успешно купили {item_name} в количестве {item_count} за {item[1]//1000*item_count} серебрянник<:w_silver:1371597775875084399>")
            elif balance[1] >= item[1]//1000*item_count and item[1]>=1000 and (item[1]//1000*item_count>=2 and item[1]//1000*item_count<5):
                    add_item(ctx.author.id,ctx.guild.id,item_name,item_count)
                    minus_money(ctx.author.id,ctx.guild.id,item[1],item_count)
                    minus_item(item_name,item_count)
                    await ctx.send(f"{ctx.author.mention}, вы успешно купили {item_name} в количестве {item_count} за {item[1]//1000*item_count} серебрянника<:w_silver:1371597775875084399>")
            elif balance[1] >= item[1]//1000*item_count and item[1]>=1000 and item[1]//1000>=5:
                    add_item(ctx.author.id,ctx.guild.id,item_name,item_count)
                    minus_money(ctx.author.id,ctx.guild.id,item[1],item_count)
                    minus_item(item_name,item_count)
                    await ctx.send(f"{ctx.author.mention}, вы успешно купили {item_name} в количестве {item_count} за {item[1]//1000*item_count} серебрянников<:w_silver:1371597775875084399>")
            elif balance[0] >= item[1]*item_count and item[1]<1000:
                add_item(ctx.author.id,ctx.guild.id,item_name,item_count)
                minus_money(ctx.author.id,ctx.guild.id,item[1],item_count)
                minus_item(item_name,item_count)
                await ctx.send(f"{ctx.author.mention}, вы успешно купили {item_name} в количестве {item_count} за {item[1]*item_count} бронзовых<:w_bronza:1371593303883251812>")
            else:
                await ctx.send(f"{ctx.author.mention}, недостаточно средств для покупки {item_name}.")
        else:
            await ctx.send(f"{ctx.author.mention}, предмет {item_name} не найден в магазине.")

    @bot.command(help="Отключение приветствий")
    async def dwel(ctx):
        owner=ctx.guild.owner_id
        if ctx.author.id==owner:
            disable_welcome(ctx.guild.id)
            await ctx.send("Приветствия выключены. Если захотите их вновь включить, то введите команду `!ewel`")
        else:
            await ctx.send("Приветствия может включить только владелец сервера")
    
    @bot.command(help="Включение приветствий")
    async def ewel(ctx):
        owner=ctx.guild.owner_id
        if ctx.author.id==owner:
            enable_welcome(ctx.guild.id)
            await ctx.send("Приветствия включены. Если захотите их вновь включить, то введите команду `!dwel`")
        else:
            await ctx.send("Приветствия может включить только владелец сервера")
    
    @bot.command(help="тес")
    async def test(ctx):
        name=ctx.author
        await name.create_dm()
        channel=name.dm_channel
        await channel.send("Привет")
    
    @bot.command(help="Монеты")
    async def coins(ctx):
        print(ctx.channel)
    @bot.command(help="Выключение Красной зоны")
    async def drz(ctx):
        owner=ctx.guild.owner_id
        if ctx.author.id==owner:
            disable_redzone(ctx.guild.id)
            await ctx.send("Красная зона выключена")
        else:
            await ctx.send("Выключить красную зону может только владелец сервера")
    @bot.command(help="Включение Красной зоны")
    async def erz(ctx,channel:str):
        owner=ctx.guild.owner_id
        chl=discord.utils.get(ctx.guild.channels, name=channel)
        embed = discord.Embed(
            title=":x:Данный канал создан для защиты от спама или взлома. Не пишите сюда ничего, а иначе будете забанены:x:",
            description="",
            color=discord.Colour.red(),
        )
        if ctx.author.id==owner and channel!=None:
            enable_redzone(ctx.guild.id,channel)
            await chl.send(embed=embed)
        elif ctx.author.id==owner and channel==None:
            rd=search_redzone(ctx.guild.id)[0]
            if rd!=None:
                enable_redzone(ctx.guild.id,rd)
                await rd.send(embed=embed)
            else:
                await ctx.send("Вы не можете активировать красную зону без указания канала")
        else:
            await ctx.send("Активировать красную зону может только владелец сервера")