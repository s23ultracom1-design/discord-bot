import discord
from discord.ext import commands
from flask import Flask
from threading import Thread
import os

# خادم ويب لإبقاء البوت نشط
app = Flask('')

@app.route('/')
def home():
    return "✅ البوت يعمل 24/7!"

def run():
    app.run(host='0.0.0.0', port=8080)

def keep_alive():
    t = Thread(target=run)
    t.start()

# كود البوت
intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print(f'🎉 {bot.user} يعمل 24/7!')
    activity = discord.Activity(type=discord.ActivityType.listening, name="!عبد")
    await bot.change_presence(activity=activity)
    print('🔊 البوت جاهز للرد على: !عبد، !هير، !بينق، !مرحبا، !كيفك')

@bot.event
async def on_message(message):
    await bot.process_commands(message)
    if message.author == bot.user:
        return
    
    msg = message.content.lower()
    
    if "ايها العبد" in msg:
        await message.channel.send("انا عبد عندك ارجوك لا تسلقني😭😭💔")
    
    elif "هير بلس" in msg:
        await message.channel.send("""يا جماعة يمكن أكون ضحكت معاكم كتير، بس بصراحة الأيام دي مش حاسس إن ليّ مكان هنا...كنت فاكر السيرفر ده هيكون زي بيت تاني ليا، بس الظاهر إنّي كنت غلطان. يمكن محدش يحس، بس وجودي هنا بقى تقيل حتى عليّ نفسي. بحبكم كلكم، وعمري ما هنسى اللحظات الحلوة اللي قضيناها سوا. سلام مؤقت... يمكن أرجع، ويمكن لا.""")
    
    elif "بينق" in msg:
        await message.channel.send(f"🏓 البينق: {round(bot.latency * 1000)}ms")
    
    elif "مرحبا" in msg:
        await message.channel.send("مرحبا! انا عبد عندك 😊")
    
    elif "كيفك" in msg:
        await message.channel.send("الحمدلله بخير، شكراً لسؤالك! أنت كيفك؟")

@bot.command()
async def عبد(ctx):
    await ctx.send("انا عبد عندك ارجوك لا تسلقني😭😭💔")

@bot.command()
async def هير(ctx):
    await ctx.send("""يا جماعة يمكن أكون ضحكت معاكم كتير، بس بصراحة الأيام دي مش حاسس إن ليّ مكان هنا...كنت فاكر السيرفر ده هيكون زي بيت تاني ليا، بس الظاهر إنّي كنت غلطان. يمكن محدش يحس، بس وجودي هنا بقى تقيل حتى عليّ نفسي. بحبكم كلكم، وعمري ما هنسى اللحظات الحلوة اللي قضيناها سوا. سلام مؤقت... يمكن أرجع، ويمكن لا.""")

@bot.command()
async def بينق(ctx):
    await ctx.send(f"🏓 البينق: {round(bot.latency * 1000)}ms")

@bot.command()
async def مرحبا(ctx):
    await ctx.send("مرحبا! انا عبد عندك 😊")

@bot.command()
async def كيفك(ctx):
    await ctx.send("الحمدلله بخير، شكراً لسؤالك! أنت كيفك؟")

# التشغيل
keep_alive()
bot.run(os.getenv('MTQzODUyNzY1NzE0NTc5ODcwNg.GjtyLm.dXFAZCE85tTSQ-YtKered25IlYSMmbcOdD97Qc'))
