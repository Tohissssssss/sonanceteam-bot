import telebot
from telebot import types

TOKEN = "8963664398:AAHpcTk4J6kgyZ1nrCdxLAr5wxTJwCZ5wYY"

bot = telebot.TeleBot(TOKEN)

# ذخیره کاربران
def save_user(user_id):

    file = open("users.txt", "a")

    file.write(str(user_id) + "\n")

    file.close()

# شروع ربات
@bot.message_handler(commands=['start'])
def start(message):

    save_user(message.chat.id)

    markup = types.InlineKeyboardMarkup(row_width=2)

    btn1 = types.InlineKeyboardButton(
        "🎙 دوبله‌های سونانس",
        callback_data="dub"
    )

    btn2 = types.InlineKeyboardButton(
        "🎤 تست صدای سونانس",
        callback_data="test"
    )

    btn3 = types.InlineKeyboardButton(
        "🎓 کلاس‌های آموزشی سونانس",
        callback_data="classes"
    )

    btn4 = types.InlineKeyboardButton(
        "🌐 سایت سونانس",
        callback_data="site"
    )

    btn5 = types.InlineKeyboardButton(
        "📞 پشتیبانی سونانس",
        callback_data="support"
    )

    btn6 = types.InlineKeyboardButton(
        "🌍 شبکه‌های اجتماعی سونانس",
        callback_data="social"
    )

    btn7 = types.InlineKeyboardButton(
        "ℹ️ درباره سونانس",
        callback_data="about"
    )

    markup.add(btn1, btn2)
    markup.add(btn3, btn4)
    markup.add(btn5, btn6)
    markup.add(btn7)

    bot.send_message(
        message.chat.id,
        "🎭 به ربات رسمی گروه هنری سونانس خوش اومدی\n\nیکی از گزینه‌ها رو انتخاب کن 👇",
        reply_markup=markup
    )

# مدیریت دکمه‌ها
@bot.callback_query_handler(func=lambda call: True)
def callback(call):

    # دوبله‌ها
    if call.data == "dub":

        bot.answer_callback_query(
            call.id,
            "🎙 دوبله‌های سونانس"
        )

        bot.send_message(
            call.message.chat.id,
            "🎙 جدیدترین دوبله‌های سونانس به‌زودی اینجا قرار می‌گیرن"
        )

    # تست صدا
    elif call.data == "test":

        bot.answer_callback_query(
            call.id,
            "🎤 تست صدا"
        )

        bot.send_message(
            call.message.chat.id,
            "🎤 اطلاعات تست صدای سونانس به‌زودی اینجا قرار می‌گیره"
        )

    # کلاس‌ها
    elif call.data == "classes":

        bot.answer_callback_query(
            call.id,
            "🎓 کلاس‌های آموزشی"
        )

        bot.send_message(
            call.message.chat.id,
            "🎓 اطلاعات کلاس‌های آموزشی سونانس به‌زودی اضافه میشه"
        )

    # سایت
    elif call.data == "site":

        bot.answer_callback_query(
            call.id,
            "🌐 سایت سونانس"
        )

        bot.send_message(
            call.message.chat.id,
            "🌐 سایت رسمی سونانس:\nhttps://example.com"
        )

    # پشتیبانی
    elif call.data == "support":

        bot.answer_callback_query(
            call.id,
            "📞 پشتیبانی"
        )

        bot.send_message(
            call.message.chat.id,
            "📞 ارتباط با پشتیبانی:\n@support"
        )

    # شبکه‌های اجتماعی
    elif call.data == "social":

        bot.answer_callback_query(
            call.id,
            "🌍 شبکه‌های اجتماعی"
        )

        bot.send_message(
            call.message.chat.id,
            "🌍 شبکه‌های اجتماعی سونانس:\n\nاینستاگرام:\n@sonans\n\nیوتیوب:\nSonans"
        )

    # درباره ما
    elif call.data == "about":

        bot.answer_callback_query(
            call.id,
            "ℹ️ درباره سونانس"
        )

        bot.send_message(
            call.message.chat.id,
            "ℹ️ گروه هنری سونانس در زمینه دوبله، گویندگی و آموزش فعالیت می‌کند."
        )

print("ربات گروه هنری سونانس اجرا شد")

bot.infinity_polling()
