import discord,asyncio,random
from discord.ext import commands
from imports import *
from boot import *
from datetime import datetime, timedelta
intents = discord.Intents.all()
bot = commands.Bot(command_prefix="!", intents=intents, help_command=None)
t=access()["ib"]

async def add_cash():
    print("0")
    while(True):
        await asyncio.sleep(21600)
        servers=bot.guilds
        for i in servers:
            add_cash_biz(i.id)
        write_log("Монеты в бизнесы начислены")

async def update_shop():
    print("1")
    while(True):
        await asyncio.sleep(604800)
        update_magazin()

def autoreg(guild):
    mems=guild.members
    for i in mems:
        if str(i).find("(")!=-1:
            idu=guild.get_member_named(str(i).split("(")[1][0:-1]).id
            name=str(i).split("(")[0][0:-1]
            add_user(idu,name,guild.id)
@bot.event
async def on_ready():
    print(f"Logged in as {bot.user.name}")
    write_log("Бот запущен")
    await bot.change_presence(activity=discord.Game(name="!help"))
    task1=asyncio.create_task(update_shop())
    task2=asyncio.create_task(add_cash())
    await task1
    await task2
    return
    print("Started without errors!")
@bot.event
async def on_message(message):
    rz=search_redzone(message.guild.id)[0]
    if message.author != bot.user and message.channel.name!=rz:
        me=str(message.content)
        if me.find("!")==-1 or me.find("!")!=0:
            add_money(message.author.id,message.guild.id,2)
        else:
            await bot.process_commands(message)
    elif message.author != bot.user and message.channel.name==rz:
            add_filter(message.author.id,message.author.name,"Спам-бот")
            await message.guild.ban(message.author,reason="Спам-бот")
            await bot.process_commands(message)
    elif message.author == bot.user and (message.channel.name==rz or message.channel.name!=rz):
        await bot.process_commands(message)
@bot.event
async def on_member_join(member: discord.Member):
    guild=member.guild
    filt=search_filter(member.id)
    user=check_user(member.id,guild.id)
    wel=search_welcome(guild.id)
    if filt==None:
        if user==None and wel=="Включены":
            add_user(member.id,member.name,guild.id)
            h=random.randint(1,5)
            global desc_hi
            match h:
                case 1:
                    desc_hi="*(Взяла листок бумаги и перо)* Назовите своё имя. *(Записывает имя)* Угу. *(Отложила перо в сторону)* Вы зарегистрированы в железном банке. *(Протягивает заполненный бланк регистрации)* Каждый раз при обращении показывайте этот бланк. Он нужен... *(Вы хватаете регистратора за руку)* Ч-ч-что вы делаете? *(Девушка покраснела из-за вашего вопроса)* М-меня з-зовут Л-Лия. *(Вы разворачиваетесь и начинаете уходить)* П-приятного пользования!"
                case 2:
                    desc_hi="*(Взяла листок бумаги и перо)* Имя? *(Записывает имя)* Мгм. *(Отложила перо в сторону)* Вы зарегистрированы в железном банке и как наш клиент можете получать деньги в любом...*(Вы пытаетесь схватить регистратора за руку, но она ударила вас в грудь)* Наивная попытка. Я не первый раз уже вижу эту картину. Я попрошу вас уйти, но перед этим скажу чтобы вы отстали. Меня зовут Алимия, а теперь уходите. *(Вы разочарованно разворачиваетесь и начинаете уходить)* Приятного пользования нашими услугами"
                case 3:
                    desc_hi="*(Взяла листок бумаги и перо)* Как вас зовут? *(Записывает имя)* *(Отложила перо в сторону)* Всё. Теперь являясь нашим клиентом вы можете получать деньги в любом отделении*(Вы пытаетесь схватить регистратора за руку, но она отходит назад)* Я попрошу вас уйти. *(Вы просите назвать её своё имя)* Вот чего. Ещё мне не хватало каждому клиенту рассказывать своё имя *(Вы разочарованно разворачиваетесь и начинаете уходить)* Приятного пользования нашими услугами"
                case 4:
                    desc_hi="*(Взяла листок бумаги и перо)* Какое у вас имя? *(Записывает имя)* Угу. *(Отложила перо в сторону)* Теперь как наш клиент вы можете получать деньги в любом отделении...*(Вы пытаетесь схватить регистратора за руку, но она ударила вас в лицо)* Я попрошу вас уйти. *(Вы просите назвать её своё имя)* Нет. Ещё раз говорю, уходите. *(Вы разочарованно разворачиваетесь и начинаете уходить)*"
                case 5:
                    desc_hi="*(Взяла листок бумаги и перо)* Можете назвать своё имя? *(Записывает имя)* Ммм. *(Отложила перо в сторону)* Вы зарегистрированы в железном банке *(Вы пытаетесь схватить регистратора за руку, но она схватила вас в ответ)* Раз вы хотите подержаться за руки я не буду возражать *(Вы просите назвать её своё имя)* Красная воровка. *(Вы разворачиваетесь и начинаете уходить)* Приятного пользования!"
            embed=discord.Embed(
                title=f"Добро пожаловать, {member.mention}!",
                description=desc_hi,
                color=discord.Colour.dark_blue(),
                )
            File=discord.File(f"images/Designer ({h}).jpeg", filename=f"Designer ({h}).jpeg")
            embed.set_image(url=f"attachment://Designer ({h}).jpeg")
            guild.system_channel.send(file=File,embed=embed)
        elif user==None and wel!="Включены":
            add_user(member.id,member.name,guild.id)
        else:
            guild.system_channel.send(f"{member.mention}, добро пожаловать на сервер {guild.name}. Сейчас мы тебя запишем")
            return
    else:
        await guild.ban(member,reason="Фильтр")
    
@bot.event
async def on_guild_join(guild):
    channel=discord.utils.get(guild.channels, name="основной")
    server=check_server(guild.id)
    if guild.system_channel==None:
        if server==None:
            add_server(guild.id,guild.name)
            await channel.send(f"{guild.owner.mention}, в настройках не указан канал для приветствий.\n Для корректной работы приветствий добавьте нужный вам канал в настройках сервера или отключите данную функцию командой `!dwel`")
            autoreg(guild)
            await channel.send("Все пользователи записаны")
        else:
            await channel.send(f"{guild.owner.mention}, в настройках не указан канал для приветствий.\n Для корректной работы приветствий добавьте нужный вам канал в настройках сервера или отключите данную функцию командой `!dwel`")
    else:
        if server==None:
            add_server(guild.id,guild.name)
            autoreg(guild)
            await guild.system_channel.send("Все пользователи записаны")
@bot.event
async def on_command_error(ctx, error):
    if isinstance(error, commands.CommandNotFound):
        await ctx.send("Команда не найдена. Пожалуйста, проверьте список команд с помощью `!help`.")
    elif isinstance(error, commands.MissingAnyRole):
        await ctx.send(f"{ctx.author.mention}, у вас нет полномочий!")
    else:
        raise error
r(bot)
bot.run(t)