import discord
from discord.ext import commands
from discord.ext.commands import cooldown
import os
import random
from boot import *
def bizs(bot):
    @bot.command(help="Бизнес")
    async def biz(ctx):
        lbizs=list_bizs(ctx.author.id,ctx.guild.id)
        embed = discord.Embed(
            title="Ваши бизнесы:",
            description="",
            color=discord.Colour.blue()
        )
        k=0
        class MenuView(discord.ui.View):
            @discord.ui.button(label="Создание бизнеса", style=discord.ButtonStyle.primary)
            async def button(self, interaction: discord.Interaction, button: discord.ui.Button):
                if button.user.id==ctx.author.id:
                    await button.message.delete()
                    await c_biz_s1(ctx)
            @discord.ui.button(label="Выход", style=discord.ButtonStyle.danger)
            async def exit_button(self, interaction: discord.Interaction, button: discord.ui.Button):
                if button.user.id==ctx.author.id:
                    await button.message.delete()
        for bi in lbizs:
            embed.add_field(name=f"Бизнес номер {bi[0]}", value=f"Название: {bi[1]}\n Тип: {bi[2]}\n Налог: {bi[3]}%\n Прибыль: {bi[4]}", inline=True)
            k+=1
        if k==0:
            embed.add_field(name="Нету бизнесов", value="", inline=True)
        else:
            class MenuView(discord.ui.View):
                @discord.ui.button(label="Создание бизнеса", style=discord.ButtonStyle.primary)
                async def button(self, interaction: discord.Interaction, button: discord.ui.Button):
                    if button.user.id==ctx.author.id:
                        await button.message.delete()
                        await c_biz_s1(ctx)
                @discord.ui.button(label="Собрать прибыль", style=discord.ButtonStyle.blurple)
                async def prib_button(self, interaction: discord.Interaction, button: discord.ui.Button):
                    if button.user.id==ctx.author.id:
                        await ctx.send(f"Вы получили {give_cash(ctx.author.id,ctx.guild.id)} бронзовых монет<:w_bronza:1371593303883251812> со всех имеющихся бизнесов")
                        await button.message.delete()
                @discord.ui.button(label="Выход", style=discord.ButtonStyle.danger)
                async def exit_button(self, interaction: discord.Interaction, button: discord.ui.Button):
                    if button.user.id==ctx.author.id:
                        await button.message.delete()
        view=MenuView()
        await ctx.send(embed=embed,view=view)
        await ctx.message.delete()
    @bot.slash_command(name="create_biz",description="Создание бизнеса")
    async def c_biz_s1(ctx, name: str):
        info_biz=[]
        info_biz.append(name)
        embed = discord.Embed(
            title="Какой бизнес вы хотите открыть?",
            description="",
            color=discord.Colour.dark_gold()
        )
        class MenuView(discord.ui.View):
            @discord.ui.button(label="Еда", style=discord.ButtonStyle.primary)
            async def button(self, interaction: discord.Interaction, button: discord.ui.Button):
                if button.user.id==ctx.author.id:
                    await button.message.delete()
                    info_biz.append("Еда")
                    info_biz.append(50)
                    info_biz.append(2)
                    await c_biz_s2(ctx)
            @discord.ui.button(label="Оружие", style=discord.ButtonStyle.primary)
            async def button1(self, interaction: discord.Interaction, button: discord.ui.Button):
                if button.user.id==ctx.author.id:
                    await button.message.delete()
                    info_biz.append("Оружие")
                    info_biz.append(25)
                    info_biz.append(5)
                    await c_biz_s2(ctx)
            @discord.ui.button(label="Минералы", style=discord.ButtonStyle.primary)
            async def button2(self, interaction: discord.Interaction, button: discord.ui.Button):
                if button.user.id==ctx.author.id:
                    await button.message.delete()
                    info_biz.append("Минералы")
                    info_biz.append(35)
                    info_biz.append(7)
                    await c_biz_s2(ctx)
            @discord.ui.button(label="Другое", style=discord.ButtonStyle.primary)
            async def button3(self, interaction: discord.Interaction, button: discord.ui.Button):
                if button.user.id==ctx.author.id:
                    await button.message.delete()
                    info_biz.append("Другое")
                    info_biz.append(30)
                    info_biz.append(10)
                    await c_biz_s2(ctx)
            @discord.ui.button(label="Назад", style=discord.ButtonStyle.primary)
            async def button4(self, interaction: discord.Interaction, button: discord.ui.Button):
                if button.user.id==ctx.author.id:
                    await button.message.delete()
                    await biz(ctx)
            @discord.ui.button(label="Выход", style=discord.ButtonStyle.danger)
            async def exit_button(self, interaction: discord.Interaction, button: discord.ui.Button):
                if button.user.id==ctx.author.id:
                    await button.message.delete()
        embed.add_field(name="Примеры:еда,оружие,минералы и т.д", value="В зависимости от типа считается налог", inline=True)
        view=MenuView()
        await ctx.respond(embed=embed,view=view)
        async def c_biz_s2(ctx):
            embed = discord.Embed(
                title="Где будет располагаться товар?",
                description="",
                color=discord.Colour.dark_gold()
                )
            class MenuView1(discord.ui.View):
                @discord.ui.button(label="Здание", style=discord.ButtonStyle.primary)
                async def button(self, interaction: discord.Interaction, button: discord.ui.Button):
                    if button.user.id==ctx.author.id:
                        await button.message.delete()
                        match info_biz[2]:
                            case 50:
                                info_biz[2]+=10
                            case 25:
                                info_biz[2]+=25
                            case 35:
                                info_biz[2]+=14
                            case 30:
                                info_biz[2]+=20
                        await c_biz_s3(ctx)
                @discord.ui.button(label="Шатёр", style=discord.ButtonStyle.primary)
                async def button1(self, interaction: discord.Interaction, button: discord.ui.Button):
                    if button.user.id==ctx.author.id:
                        await button.message.delete()
                        match info_biz[2]:
                            case 50:
                                info_biz[2]+=10
                            case 25:
                                info_biz[2]+=15
                            case 35:
                                info_biz[2]+=21
                            case 30:
                                info_biz[2]+=10
                        await c_biz_s3(ctx)
                @discord.ui.button(label="Прилавок", style=discord.ButtonStyle.primary)
                async def button2(self, interaction: discord.Interaction, button: discord.ui.Button):
                    if button.user.id==ctx.author.id:
                        await button.message.delete()
                        match info_biz[2]:
                            case 50:
                                info_biz[2]+=50
                            case 25:
                                info_biz[2]+=35
                            case 35:
                                info_biz[2]+=21
                            case 30:
                                info_biz[2]+=10
                        await c_biz_s3(ctx)
                @discord.ui.button(label="Назад", style=discord.ButtonStyle.primary)
                async def button3(self, interaction: discord.Interaction, button: discord.ui.Button):
                    if button.user.id==ctx.author.id:
                        await button.message.delete()
                        info_biz[2]=0
                        info_biz[3]=0
                        await c_biz_s1(ctx)
                @discord.ui.button(label="Выход", style=discord.ButtonStyle.danger)
                async def exit_button(self, interaction: discord.Interaction, button: discord.ui.Button):
                    if button.user.id==ctx.author.id:
                        await button.message.delete()
            embed.add_field(name="От постройки зависит число посетителей", value="", inline=True)
            view=MenuView1()
            await ctx.respond(embed=embed,view=view)
        async def c_biz_s3(ctx):
            embed = discord.Embed(
                title="Где будет располагаться постройка?",
                description="",
                color=discord.Colour.dark_gold()
            )
            class MenuView(discord.ui.View):
                @discord.ui.button(label="Площадь", style=discord.ButtonStyle.primary)
                async def button(self, interaction: discord.Interaction, button: discord.ui.Button):
                    if button.user.id==ctx.author.id:
                        await button.message.delete()
                    if info_biz[2]==60 or info_biz[2]==60 or info_biz[2]==100:
                        info_biz[2]*=2
                    elif info_biz[2]==50 or info_biz[2]==40 or info_biz[2]==60:
                        info_biz[2]+=60
                    elif info_biz[2]==49 or info_biz[2]==56:
                        info_biz[2]+=14
                    elif info_biz[2]==50 or info_biz[2]==40:
                        info_biz[2]+=10
                    create_biz(info_biz[0],info_biz[1],ctx.guild.id,ctx.author.id,info_biz[2],info_biz[3])
                    await ctx.respond("Бизнес был успешно создан")
                @discord.ui.button(label="Квартал", style=discord.ButtonStyle.primary)
                async def button1(self, interaction: discord.Interaction, button: discord.ui.Button):
                    if button.user.id==ctx.author.id:
                        await button.message.delete()
                        if info_biz[2]==60 or info_biz[2]==60 or info_biz[2]==100:
                            info_biz[2]+=10
                        elif info_biz[2]==50 or info_biz[2]==40 or info_biz[2]==60:
                            info_biz[2]+=20
                        elif info_biz[2]==49 or info_biz[2]==56:
                            info_biz[2]+=28
                        elif info_biz[2]==50 or info_biz[2]==40:
                            info_biz[2]+=30
                        create_biz(info_biz[0],info_biz[1],ctx.guild.id,ctx.author.id,info_biz[2],info_biz[3])
                        await ctx.respond("Бизнес был успешно создан")
                @discord.ui.button(label="Рядом с домом", style=discord.ButtonStyle.primary)
                async def button2(self, interaction: discord.Interaction, button: discord.ui.Button):
                    if button.user.id==ctx.author.id:
                        await button.message.delete()
                        if info_biz[2]==60 or info_biz[2]==60 or info_biz[2]==100:
                            info_biz[2]+=2
                        elif info_biz[2]==50 or info_biz[2]==40 or info_biz[2]==60:
                            info_biz[2]+=30
                        elif info_biz[2]==49 or info_biz[2]==56:
                            info_biz[2]+=7
                        elif info_biz[2]==50 or info_biz[2]==40:
                            info_biz[2]+=10
                        create_biz(info_biz[0],info_biz[1],ctx.guild.id,ctx.author.id,info_biz[2],info_biz[3])
                        await ctx.respond("Бизнес был успешно создан")
                @discord.ui.button(label="Назад", style=discord.ButtonStyle.primary)
                async def button3(self, interaction: discord.Interaction, button: discord.ui.Button):
                    if button.user.id==ctx.author.id:
                        await button.message.delete()
                        if info_biz[2]==60 or info_biz[2]==60 or info_biz[2]==100:
                            info_biz[2]=50
                        elif info_biz[2]==50 or info_biz[2]==40 or info_biz[2]==60:
                            info_biz[2]=25
                        elif info_biz[2]==49 or info_biz[2]==56:
                            info_biz[2]=35
                        elif info_biz[2]==50 or info_biz[2]==40:
                            info_biz[2]=30
                        await c_biz_s2(ctx)
                @discord.ui.button(label="Выход", style=discord.ButtonStyle.danger)
                async def exit_button(self, interaction: discord.Interaction, button: discord.ui.Button):
                    if button.user.id==ctx.author.id:
                        await button.message.delete()
                embed.add_field(name="От места зависит число посетителей", value="", inline=True)
            view=MenuView()
            await ctx.respond(embed=embed,view=view)