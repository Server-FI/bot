import discord
from discord.ext import commands
from discord import ui
from boot import *
from datetime import datetime, timedelta
moders={1087145434268569601}
data=44#uload_data()
#na=data["Note"]
def setup2(bot):
    @bot.command(help="Тест")
    async def t1(ctx):
        c=bot.get_channel(935167277219856465)
        if discord.on_connect(ctx.author)==False:
            await ctx.send("Пользователь не в канале")
        else:
            await ctx.author.move_to(c)
    @bot.command(help="Таймаут")
    @commands.has_any_role(1260010039641505812)
    async def to(ctx,member:discord.Member,t:int,r:str):
        for i in moders:
            if member.roles!=i:
                if t >= 24:
                    try:
                        hours = t / 24
                        t_d = datetime.now() + timedelta(days=hours)
                        await member.timeout(t_d, reason=r)
                        await ctx.send(f'{ctx.author.mention} пользователь {member.name} успешно отправлен в темницу до {t_d.strftime("%d.%m %H:%M:%S")}!')
                        na1 = next((na1 for na1 in na if na1["id"] == member.name), None)
                        na2=na1.get("naks",[])
                        if hours==1:
                            nak=f"Таймаут. Выдано:{ctx.author.name} на {hours} день по причине:{r}."
                            na2.append(nak)
                            #usave_data(data)
                        else:
                            nak=f"Таймаут. Выдано:{ctx.author.name} на {t} по причине:{r}."
                            na2.append(nak)
                            #usave_data(data)
                    except Exception as e:
                        await ctx.send(f'Ошибка: {e}')
                else:
                    try:
                        t_d = datetime.now() + timedelta(hours=t)
                        await member.timeout(t_d, reason=r)
                        await ctx.send(f'{ctx.author.mention} пользователь {member.name} успешно отправлен в темницу до {t_d.strftime("%d.%m %H:%M:%S")}!')
                        na1 = next((na1 for na1 in na if na1["id"] == member.name), None)
                        na2=na1.get("naks",[])
                        if t==1:
                            nak=f"Таймаут. Выдано:{ctx.author.name} на {t} час по причине:{r}."
                            na2.append(nak)
                            #usave_data(data)
                        elif t==3:
                            nak=f"Таймаут. Выдано:{ctx.author.name} на {t} часа по причине:{r}."
                            na2.append(nak)
                            #usave_data(data)
                    except Exception as e:
                        await ctx.send(f'Ошибка: {e}')
            else:
                await ctx.send(f'{ctx.author.mention} вы не можете отправить стражу в темницу.')
    @bot.command(help="Антаймаут")
    async def unto(ctx,member:discord.Member,r:str):
        if member.timed_out==True:
            await member.remove_timeout()
            await ctx.send(f'{ctx.author.mention} пользователь {member.name} вышел из темницы.')
            na1 = next((na1 for na1 in na if na1["id"] == member.name), None)
            na2=na1.get("naks",[])
            nak=f"Снятие таймаута. Выполнено:{ctx.author.name} по причине:{r}."
            na2.append(nak)
            #usave_data(data)
        else:
            await ctx.send(f'{ctx.author.mention} данный пользователь не в темнице.')
    @bot.command(help="Мут")
    @commands.has_any_role(1260010039641505812)
    async def mu(ctx,member:discord.Member,t:int,r:str):
        for i in moders:
            if member.roles!=i:
                if t >= 24:
                    unm=datetime.now()+timedelta(days=t/24)
                    await member.edit(mute=True)
                    na1 = next((na1 for na1 in na if na1["id"] == member.name), None)
                    na2=na1.get("naks",[])
                    if t==1:
                        nak=f"Мут. Выдано:{ctx.author.name} на {t/24} день по причине:{r}."
                        na2.append(nak)
                        #usave_data(data)
                else:
                    unm=datetime.now()+timedelta(minutes=t)
                    await member.edit(mute=True)
                    await ctx.send(f'{ctx.author.mention} пользователь {member.name} успешно заглушён до {unm.strftime("%d.%m %H:%M:%S")}!')
                    na1 = next((na1 for na1 in na if na1["id"] == member.name), None)
                    na2=na1.get("naks",[])
                    nak=f"Мут. Выдано:{ctx.author.display_name} на {t} часа по причине:{r}."
                    na2.append(nak)
                    #usave_data(data)
            else:
                await ctx.send(f'{ctx.author.mention} вы не можете заглушить стражу.')
        while datetime.now()<=unm:
            if datetime.now()>=unm:
                await member.edit(mute=False)
    @bot.command(help="Анмут")
    @commands.has_any_role(1260010039641505812)
    async def unmu(ctx,member:discord.Member,r:str):
        if member.voice.mute==True:
            await member.edit(mute=False)
            await ctx.send(f"{ctx.author.mention} пользователь {member.name} успешно размучен.")
            na1 = next((na1 for na1 in na if na1["id"] == member.name), None)
            na2=na1.get("naks",[])
            nak=f"Снятие мута. Выполнено:{ctx.author.name} по причине:{r}."
            na2.append(nak)
            #usave_data(data)
        else:
            await ctx.send(f"{ctx.author.mention} пользователь {member.name} не замучен.")
    @bot.command(help="Журнал нарушений")
    async def aunaks(ctx,interaction: discord.Interaction):
        na1 = next((na1 for na1 in na if na1["id"] == ctx.author.name), None)
        na2=na1.get("naks",[])
        embed = discord.Embed(
                title="Нарушения",
                description="",
                color=discord.Colour.red(),
                )
        answer = "нету" if na2 is None else "Есть"
        if answer=="нету":
            embed.add_field(name="Неимеется нарушений", value="Вы порядочный человек(пока)", inline=False)
            await interaction.response.send_message(embed=embed,ephemeral=True)
        else:
            for i in na2:
                embed.add_field(name=i, value="", inline=False)
                await interaction.response.send_message(embed=embed,ephemeral=True)