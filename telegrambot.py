from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CallbackQueryHandler, CommandHandler, MessageHandler, ContextTypes, filters

TOKEN = '8359013122:AAG9sWozZ-xReD5mlStk1NbAZLKGradGeKk'
ADMIN_CHAT_ID = 28178860

# منوی اصلی
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("🛍 لیست محصولات", callback_data='products')],
        [InlineKeyboardButton("💳 افزایش موجودی", callback_data='charge')],
        [InlineKeyboardButton("👤 حساب کاربری", callback_data='account')],
        [InlineKeyboardButton("💰 قیمت خدمات", callback_data='pricing')],
        [InlineKeyboardButton("📜 قوانین", callback_data='rules')],
        [InlineKeyboardButton("🎧 پشتیبانی", callback_data='support')],
        [InlineKeyboardButton("🔍 پیگیری سفارش", callback_data='track')],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text("به فروشگاه ممبر و فالوور خوش آمدید!\nلطفاً یک گزینه را انتخاب کنید:", reply_markup=reply_markup)

# منوی لیست محصولات
async def show_products(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("🟢 ممبر ایرانی گروه", callback_data='prod_group')],
        [InlineKeyboardButton("📢 ممبر ایرانی کانال", callback_data='prod_channel')],
        [InlineKeyboardButton("💎 رفرال ارز", callback_data='prod_referral')],
        [InlineKeyboardButton("⭐ استارز ادد لیست", callback_data='prod_stars')],
        [InlineKeyboardButton("👑 پرمیوم تلگرام", callback_data='prod_premium')],
        [InlineKeyboardButton("💬 ریکشن", callback_data='prod_reaction')],
        [InlineKeyboardButton("👁 ویو تلگرام", callback_data='prod_views')],
        [InlineKeyboardButton("🔙 بازگشت به منوی اصلی", callback_data='back_to_main')],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    query = update.callback_query
    await query.message.reply_text("لطفاً یکی از خدمات زیر را انتخاب کنید:", reply_markup=reply_markup)

# مدیریت دکمه‌ها
async def menu_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    selection = query.data

    if selection == 'products':
        return await show_products(update, context)

    elif selection == 'prod_group':
        await query.message.reply_text("🟢 ممبر ایرانی گروه:\n- قیمت: 50,000 تومان / 1000 عدد\n- تحویل: فوری")
    elif selection == 'prod_channel':
        await query.message.reply_text("📢 ممبر کانال:\n- قیمت: 45,000 تومان / 1000 عدد")
    elif selection == 'prod_referral':
        await query.message.reply_text("💎 رفرال ارز:\n- از طریق ثبت نام در پروژه‌ها")
    elif selection == 'prod_stars':
        await query.message.reply_text("⭐ استارز (Add List):\n- قیمت: متغیر\nبا پشتیبانی تماس بگیرید.")
    elif selection == 'prod_premium':
        await query.message.reply_text("👑 پرمیوم تلگرام:\n- قیمت: 120,000 تومان / ماهانه")
    elif selection == 'prod_reaction':
        await query.message.reply_text("💬 ریکشن:\n- انواع ایموجی قابل انتخاب\n- قیمت: هر 1000 عدد، 25,000 تومان")
    elif selection == 'prod_views':
        await query.message.reply_text("👁 ویو پست:\n- قیمت: هر 1000 ویو، 10,000 تومان")
    elif selection == 'back_to_main':
        return await start(update, context)
    else:
        responses = {
            "charge": "💳 برای افزایش موجودی، لطفاً مبلغ را وارد کرده و درگاه پرداخت را انتخاب کنید.",
            "account": f"👤 اطلاعات حساب:\nنام: {query.from_user.first_name}\nآیدی عددی: {query.from_user.id}",
            "pricing": "💰 قیمت خدمات:\n- ممبر ایرانی گروه: هر 1000 عدد = 50,000 تومان\n- فالوور ایرانی اینستا: هر 1000 عدد = 80,000 تومان",
            "rules": "📜 قوانین استفاده:\n1. بازگشت وجه نداریم\n2. ثبت سفارش = تأیید قوانین",
            "support": "🎧 برای پشتیبانی با آیدی زیر تماس بگیرید:\n@YourSupportUsername",
            "track": "🔍 لطفاً شناسه سفارش خود را ارسال کنید (قابل توسعه در آینده)"
        }

        message = responses.get(selection, "❗ این گزینه هنوز پیاده‌سازی نشده است.")
        await query.message.reply_text(message)

# ذخیره سرویس انتخاب‌شده
async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    service = query.data
    context.user_data['service'] = service
    await query.message.reply_text("لطفاً لینک یا آیدی مقصد را وارد کنید (مثلاً @groupname):")

# دریافت مقصد سفارش و ارسال به ادمین
async def text_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    service = context.user_data.get('service')
    if not service:
        await update.message.reply_text("لطفاً ابتدا یک سرویس از منوی /start انتخاب کنید.")
        return

    target = update.message.text
    user = update.message.from_user

    service_map = {
        'prod_group': "🟢 ممبر ایرانی گروه",
        'prod_channel': "📢 ممبر ایرانی کانال",
        'prod_referral': "💎 رفرال ارز",
        'prod_stars': "⭐ استارز تلگرام",
        'prod_premium': "👑 پرمیوم تلگرام",
        'prod_reaction': "💬 ریکشن",
        'prod_views': "👁 ویو تلگرام",
    }

    message = f"""📥 سفارش جدید
👤 کاربر: @{user.username if user.username else user.first_name}
🛒 سرویس: {service_map.get(service, 'نامشخص')}
🔗 مقصد: {target}
"""

    await context.bot.send_message(chat_id=ADMIN_CHAT_ID, text=message)
    await update.message.reply_text("✅ سفارش شما ثبت شد. در اسرع وقت با شما تماس خواهیم گرفت.")
    context.user_data.clear()

# اجرای ربات
if __name__ == '__main__':
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler('start', start))
    app.add_handler(CallbackQueryHandler(menu_handler))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, text_handler))

    print("Bot is running...")
    app.run_polling()
