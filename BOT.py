import random
from telegram import InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Updater, CommandHandler, CallbackQueryHandler

TOKEN = "8823316054:AAFSbKzAep3tW2KbPUOTX2BmXrxwBJjnpTs"  # ganti dengan token dari BotFather


# ================= START MENU =================
def start(update, context):
    keyboard = [
        [InlineKeyboardButton("✊🖐✌️ Batu Kertas Gunting", callback_data="rps")],
        [InlineKeyboardButton("🧠 Tebak-tebakan", callback_data="quiz")]
    ]

    reply_markup = InlineKeyboardMarkup(keyboard)

    update.message.reply_text(
        "🎮 Selamat datang di Game Bot!\nPilih game di bawah:",
        reply_markup=reply_markup
    )


# ================= CALLBACK BUTTON =================
def button_handler(update, context):
    query = update.callback_query
    query.answer()
    data = query.data

    # ===== MENU GAME RPS =====
    if data == "rps":
        keyboard = [
            [
                InlineKeyboardButton("✊ Batu", callback_data="rps_batu"),
                InlineKeyboardButton("🖐 Kertas", callback_data="rps_kertas"),
                InlineKeyboardButton("✌️ Gunting", callback_data="rps_gunting")
            ]
        ]

        query.edit_message_text(
            "✊🖐✌️ Pilih pilihanmu:",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )

    # ===== HASIL RPS =====
    elif data.startswith("rps_"):
        user = data.split("_")[1]
        bot_choice = random.choice(["batu", "kertas", "gunting"])

        if user == bot_choice:
            result = "🤝 Seri!"
        elif (user == "batu" and bot_choice == "gunting") or \
             (user == "kertas" and bot_choice == "batu") or \
             (user == "gunting" and bot_choice == "kertas"):
            result = "🎉 Kamu Menang!"
        else:
            result = "😢 Kamu Kalah!"

        query.edit_message_text(
            f"🎮 Batu Kertas Gunting\n\n"
            f"Kamu: {user}\n"
            f"Bot: {bot_choice}\n\n"
            f"{result}"
        )

    # ===== MENU QUIZ =====
    elif data == "quiz":
        keyboard = [
            [InlineKeyboardButton("Mulai", callback_data="quiz_start")]
        ]

        query.edit_message_text(
            "🧠 Siap tebak-tebakan?",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )

    # ===== SOAL QUIZ =====
    elif data == "quiz_start":
        keyboard = [
            [InlineKeyboardButton("Kelelawar", callback_data="ans_benar")],
            [InlineKeyboardButton("Ayam", callback_data="ans_salah")],
            [InlineKeyboardButton("Kucing", callback_data="ans_salah")]
        ]

        query.edit_message_text(
            "🧠 Apa hewan yang bisa terbang tapi bukan burung?",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )

    # ===== JAWABAN QUIZ =====
    elif data == "ans_benar":
        query.edit_message_text("🎉 Benar! Jawabannya kelelawar 🦇")

    elif data.startswith("ans_salah"):
        query.edit_message_text("😢 Salah! Coba lagi ya")


# ================= MAIN BOT =================
def main():
    updater = Updater(TOKEN, use_context=True)
    dp = updater.dispatcher

    dp.add_handler(CommandHandler("start", start))
    dp.add_handler(CallbackQueryHandler(button_handler))

    updater.start_polling()
    updater.idle()


if __name__ == "__main__":
    main()