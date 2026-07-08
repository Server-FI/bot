import discord
from discord.ext import commands
from boot import *
def guilds(bot):
    @bot.slash_command(name='guilds_list',description="Список гильдий")
    async def gl(ctx):
        guild=search_guilds(ctx.guild.id)
        embed=discord.Embed(
            title=f"Список Гильдий",
            description="",
            color=discord.Colour.gold()
            )
        for i in guild:
            embed.add_field(name=i[0],value=f"Участники: {i[2]}/{i[3]}\n Тип: {i[1]}",inline=False)
        await ctx.respond(embed=embed)
    @bot.slash_command(name='guild_create',description="Создать свою гильдию")
    async def gc(ctx,name:str,type:str):
        guild=ctx.guild
        owner=check_member_guild(ctx.author.id,guild.id)[0]
        uniq_guild=search_guild(name,guild.id)
        match uniq_guild:
            case None:
                match type.lower():
                    case "открытый":
                        if owner==None:
                            add_guild(ctx.author.id,name,type.lower().capitalize(),guild.id)
                            await ctx.respond(f"{ctx.author.mention}. Гильдия {name.capitalize()} создана")
                        else:
                            await ctx.respond(f"{ctx.author.mention}. Вы не можете основать гильдию находясь в другой")
                    case "по приглашению":
                        if owner==None:
                            add_guild(ctx.author.id,name,type.lower().capitalize(),guild.id)
                            await ctx.respond(f"{ctx.author.mention}. Гильдия {name.capitalize()} создана")
                        else:
                            await ctx.respond(f"{ctx.author.mention}. Вы не можете основать гильдию находясь в другой")
                    case "закрытый":
                        if owner==None:
                            add_guild(ctx.author.id,name,type.lower().capitalize(),guild.id)
                            await ctx.respond(f"{ctx.author.mention}. Гильдия {name.capitalize()} создана")
                        else:
                            await ctx.respond(f"{ctx.author.mention}. Вы не можете основать гильдию находясь в другой")
                    case _:
                        await ctx.respond(f"{ctx.author.mention}. Тип гильдии может быть только открытым, по приглашению или закрытым")
            case _:
                await ctx.respond(f"{ctx.author.mention}. Вы не можете основать гильдию с названием чужой")
    @bot.slash_command(name='guild_join',description="Присоединиться к гильдии")
    async def gj(ctx,name:str):
        guild=search_guild(name,ctx.guild.id)
        member=check_member_guild(ctx.author.id,ctx.guild.id)[0]
        match member:
            case None:
                if guild!=None:
                    match guild[1]:
                        case "Открытый":
                            if guild[2]<guild[3]:
                                join_guild(ctx.author.id,ctx.author.name,ctx.guild.id,name)
                                await ctx.respond(f"{ctx.author.mention} вы присоединились к гильдии {name}")
                            else:
                                await ctx.respond("К сожалению все места в гильдии заняты")
                        case "По приглашению":
                            if guild[2]<guild[3]:
                                owner=check_owner_guild(ctx.guild.id,name)
                                await ctx.guild.get_member(owner).create_dm()
                                channel=ctx.guild.get_member(owner).dm_channel
                                embed = discord.Embed(
                                     title=f"Пользователь под именем {ctx.author.display_name} хочет присоединиться к вашей гильдии",
                                     description="",
                                     color=discord.Colour.greyple()
                                     )
                                class MenuView(discord.ui.View):
                                    @discord.ui.button(label="Принять", style=discord.ButtonStyle.green)
                                    async def button1(self, interaction: discord.Interaction, button: discord.ui.Button):
                                        join_guild(ctx.author.id,ctx.author.name,ctx.guild.id,name)
                                        await button.message.delete()
                                        await channel.send("Пользователь принят в гильдию")
                                        await ctx.author.create_dm()
                                        channelm=ctx.author.dm_channel
                                        await channelm.send(f"Ваша заявка в гильдию {name} была принята.")
                                    @discord.ui.button(label="Отклонить", style=discord.ButtonStyle.red)
                                    async def button2(self, interaction: discord.Interaction, button: discord.ui.Button):
                                        await button.message.delete()
                                        await ctx.author.create_dm()
                                        channelm=ctx.author.dm_channel
                                        await channelm.send(f"Ваша заявка в гильдию {name} была отклонена.")
                                view = MenuView()
                                await channel.send(embed=embed,view=view)
                                await ctx.respond("Ваша заявка отправлена")
                            else:
                                await ctx.respond("К сожалению все места в гильдии заняты")
                        case "Закрытый":
                            if guild[2]<guild[3]:
                                await ctx.respond(f"Данная гильдия не принимает людей в открытую или по заявкам. Обратитесь к основателю или участникам гильдии")
                            else:
                                await ctx.respond("К сожалению все места в гильдии заняты")
                else:
                    await ctx.respond(f"{ctx.author.mention}. Такой гильдии не существует")
            case _:
                await ctx.respond(f"{ctx.author.mention}. Вы не можете присоединиться к гильдии находясь в другой")
    @bot.slash_command(name='guild_leave',description="Покинуть гильдию")
    async def gl(ctx):
        member=check_member_guild(ctx.author.id,ctx.guild.id)
        owner=search_guild1(member[0])[5]
        if member!=None and owner!=member[1]:
            leave_guild(ctx.author.id,ctx.guild.id)
            await ctx.respond(f"{ctx.author.mention}. Вы покинули гильдию")
        elif member!=None and owner==member[1]:
            await ctx.respond(f"{ctx.author.mention}. Вы не можете покинуть гильдию в которой являетесь основателем. Передайте ваши права другому человеку")
        elif member==None and owner!=member[1]:
            await ctx.respond(f"{ctx.author.mention}. Вы не можете покинуть гильдию в которой не состоите")
    @bot.slash_command(name='replace_owner',description="Смена владельца гильдии")
    async def ro(ctx,member: discord.Member):
        memb=check_member_guild(ctx.author.id,ctx.guild.id)
        owner=search_guild1(memb[0])
        nom=check_member_guild(member.id,ctx.guild.id)
        if member.id==ctx.author.id:
            await ctx.respond(f"{ctx.author.mention}. Вы не можете передать права самому себе")
        else:
            match memb:
                case None:
                    await ctx.respond(f"{ctx.author.mention}. Вы не можете передать права на гильдию не находясь в ней")
                case _:
                    if nom[0]==memb[0]:
                        if owner[5]==memb[1]:
                            replace_owner(owner[0],nom[1])
                            await ctx.respond(f"{ctx.author.mention}. Вы передали права владельца гильдии пользователю {member.display_name}")
                        else:
                            await ctx.respond(f"{ctx.author.mention}. Вы не можете передать права не являясь владельцем")
                    else:
                        await ctx.respond(f"{ctx.author.mention}. Вы не можете передать права человеку из чужой гильдии")