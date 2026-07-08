import discord
from discord.ext import commands
from command import *
from menus import *
from discord.ext.commands import cooldown
import random
from datetime import datetime, timedelta
data=44#uload_data()
def setup_s(bot):
    @bot.slash_command(name='ticket', description='Создание тикета в технический отдел')
    async def ticket(ctx):
        v=ctx.author.name
        guild = ctx.guild
        embed = discord.Embed(
            title="Тех.поддержка",
            description="Нажимать кнопку для создания тикета",
            color=discord.Colour.red()
        )
        ti=data["Tiks"]
        ow={guild.default_role: discord.PermissionOverwrite(read_messages=False)}
        cat = discord.utils.get(ctx.guild.categories, name="--тех---")
        new_t={
            "id":len(ti)+1,
            "Статус":"Открыт",
            "id_channel": discord.utils.get(ctx.guild.channels, name=f"Тикет №{new_t['id']}")
        }
        class MenuView1(discord.ui.View):
            @discord.ui.button(label="Создать", style=discord.ButtonStyle.primary)
            async def button(self, interaction: discord.Interaction, button: discord.ui.Button):
                channel= await guild.create_text_channel(name=f"Тикет №{new_t['id']}",category=cat,overwrites=ow)
                ti.append(new_t)
                await channel.send(f"{ctx.author.mention}, опишите вашу проблему")
                #usave_data(data)
        view=MenuView1()
        await ctx.respond(embed=embed,view=view)
    @bot.slash_command(name='close_ticket', description='Закрытие тикета')
    async def c_t(ctx):
        channel=ctx.channel
        guild = ctx.guild
        ti=data["Tiks"]
        for i in ti:
            if i["id"]==channel.name[7:]:
                i["Статус"]="Закрыто"
                await channel.delete()
        #usave_data(data)
    #@bot.slash_command(name='role',description="Роли пользователя")
    async def role(ctx, member:discord.Member):
        embed = discord.Embed(
                title=f"Информация о ролях {member.display_name}",
                description="",
                color=discord.Colour.green(),
                )
        for i in member.roles:
            if i=="новая роль":
                embed.add_field(name="", value=f'{i} ("администрация")', inline=False)
            embed.add_field(name="", value=i, inline=False)
        await ctx.send(embed=embed)
    @bot.slash_command(name='ban',description="Блокировка пользователя")
    async def ban(ctx,r:str,time:int, member:discord.Member):
        await member.ban(reason=r)
    @bot.slash_command(name='gif',description="тест гифки")
    async def gi(ctx):
        guild = ctx.guild
        role = guild.default_role
        permissions = role.permissions
        permissions.update(send_messages=False)
        await role.edit(permissions=permissions)
        await ctx.send("https://tenor.com/sQWuptg8JVA.gif")
    @bot.slash_command(name='ungif',description="тест гифки")
    async def ungi(ctx):
        guild = ctx.guild
        role = guild.default_role
        permissions = role.permissions
        permissions.update(send_messages=True)
        await role.edit(permissions=permissions)
        await ctx.send("https://tenor.com/view/%D1%82%D0%B8%D1%85%D0%BE-%D1%86%D0%B0%D1%80%D1%81%D1%82%D0%B2%D0%BE-%D0%BD%D0%B5%D0%B1%D0%B5%D1%81%D0%BD%D0%BE%D0%B5-%D0%B0%D0%BB%D0%B4%D1%83%D0%B8%D0%BD-4-gif-10117390202502879307")
    @bot.slash_command(name='photo',description="тест фотографий")
    async def photo(ctx):
        h=random.randint(1,5)
        embed=discord.Embed(
            title=f"Добро пожаловать, {member.mention}!",
            description="",
            color=discord.Colour.dark_blue(),
        )
        File=discord.File(f"images/Designer ({h}).jpeg", filename=f"Designer ({h}).jpeg")
        embed.set_image(url=f"attachment://Designer ({h}).jpeg")#{file}")
        await ctx.send(file=File,embed=embed)
    #@bot.slash_command(name='help',description="Помощь")
    #async def he(ctx):