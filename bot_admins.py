# ====================================================================
# 👑 مشرفين البوت العامين - يشتغلون بجميع السيرفرات بدون شرط صلاحية إداري
# ====================================================================

import discord
from discord import app_commands

# آيديات المستخدمين اللي يعتبرون "مشرف بوت" بكل سيرفر موجود فيه البوت
BOT_ADMIN_IDS = {
    1260957443635154975,
}


def is_bot_admin(user_id: int) -> bool:
    return user_id in BOT_ADMIN_IDS


def is_admin_or_bot_owner():
    """
    شيك يسمح بتنفيذ الأمر لو المستخدم:
    - آيديه ضمن BOT_ADMIN_IDS (بكل السيرفرات)، أو
    - عنده صلاحية Administrator بالسيرفر الحالي
    """
    async def predicate(interaction: discord.Interaction) -> bool:
        if is_bot_admin(interaction.user.id):
            return True

        if interaction.guild is not None:
            member_perms = getattr(interaction.user, "guild_permissions", None)
            if member_perms and member_perms.administrator:
                return True

        raise app_commands.MissingPermissions(["administrator"])

    return app_commands.check(predicate)
