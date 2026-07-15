# ====================================================================
# 🚀 نقطة تشغيل البوت الرئيسية (main.py)
# مسؤول فقط عن: تهيئة البوت، تحميل الإضافات (Cogs)، وتشغيل الخادم
# ====================================================================

import os
import asyncio
from threading import Thread

import discord
from discord.ext import commands
from flask import Flask

# إعداد خادم ويب لضمان عمل البوت 24 ساعة دون انقطاع على Replit
web_app = Flask('')


@web_app.route('/')
def home():
    return "Discord Bot is Alive 24/7!"


def run_web():
    web_app.run(host='0.0.0.0', port=8080)


# إعداد البوت الأساسي وتفعيل الحواسات
intents = discord.Intents.all()
bot = commands.Bot(command_prefix='!', intents=intents)

# 🔒 السيرفرات المسموحة فقط للبوت أن يعمل عليها
ALLOWED_GUILD_IDS = {1212372499006750720, 1525274654346842243}


async def leave_unauthorized_guilds():
    """يخرج البوت من أي سيرفر غير موجود ضمن قائمة السيرفرات المصرح لها بالعمل."""
    for guild in list(bot.guilds):
        if guild.id not in ALLOWED_GUILD_IDS:
            try:
                await guild.leave()
                print(f"🚪 تم الخروج من سيرفر غير مصرح به: {guild.name} ({guild.id})")
            except Exception as e:
                print(f"❌ فشل الخروج من سيرفر {guild.id}: {e}")


@bot.event
async def on_guild_join(guild: discord.Guild):
    # يمنع البوت من العمل على أي سيرفر آخر غير السيرفرات المحددة
    if guild.id not in ALLOWED_GUILD_IDS:
        print(f"🚪 انضم البوت لسيرفر غير مصرح به: {guild.name} ({guild.id})، سيتم الخروج منه.")
        await guild.leave()


@bot.event
async def on_ready():
    print(f"🔥 [تم التشغيل بنجاح]: البوت متصل الآن باسم: {bot.user}")

    # الخروج من أي سيرفر غير موجود ضمن القائمة المصرح لها
    await leave_unauthorized_guilds()

    try:
        # ربط وتحديث الأوامر التفاعلية (Slash Commands) على كل سيرفر مصرح له فقط
        total_synced = 0
        for guild_id in ALLOWED_GUILD_IDS:
            guild_obj = discord.Object(id=guild_id)
            bot.tree.copy_global_to(guild=guild_obj)
            synced = await bot.tree.sync(guild=guild_obj)
            total_synced += len(synced)

        # حذف الأوامر العامة (Global) المسجلة من قبل لمنع ظهور الأوامر مكررة
        bot.tree.clear_commands(guild=None)
        await bot.tree.sync()

        print(f"✅ تم ربط وتحديث الأوامر بنجاح على {len(ALLOWED_GUILD_IDS)} سيرفر (إجمالي {total_synced} أمر)!")
    except Exception as e:
        print(f"❌ فشل تحديث الأوامر: {e}")


async def load_extensions():
    """تحميل جميع الأنظمة (Cogs) بشكل ديناميكي من مجلد cogs/."""
    for filename in os.listdir('./cogs'):
        if filename.endswith('.py') and not filename.startswith('_'):
            extension = f'cogs.{filename[:-3]}'
            try:
                await bot.load_extension(extension)
                print(f"📦 تم تحميل الإضافة: {filename}")
            except Exception as e:
                print(f"❌ فشل تحميل الإضافة {filename}: {e}")


async def main():
    # تشغيل خادم الويب في الخلفية لضمان عمل البوت 24/7 دون توقف
    Thread(target=run_web, daemon=True).start()

    async with bot:
        await load_extensions()
        await bot.start(os.getenv('DISCORD_TOKEN'))


if __name__ == '__main__':
    asyncio.run(main())
