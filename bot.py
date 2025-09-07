from telegram import Update
from telegram.ext import Application, ChatMemberHandler, ContextTypes

TOKEN = "8149114923:AAG43jNEeO-6edN14y2B_Tx5t-vEINMuTNg"
TOPIC_ID = 19

async def welcome(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # Получаем статус нового участника
    member = update.chat_member.new_chat_member
    if member.status == "member":
        username = member.user.username if member.user.username else member.user.full_name
        await context.bot.send_message(
            chat_id=update.chat_member.chat.id,
            message_thread_id=TOPIC_ID,
            text=f"💕привет! @{username} 💕\n\n"
                 "Ты в чатике коннекта. А это отличный повод рассказать о себе и познакомиться с другими участниками чата.\n\n"
                 "Чтобы было проще, можно опираться на такой план:\n"
                 "- В какой области ты специалист или кем хочешь стать?\n"
                 "- Чем увлекаешься?\n"
                 "- Что ждёшь от коннекта?\n"
                 "- Можешь прикрепить любимый мем, цитату или трек – что угодно, чтобы передать настроение или чуть больше рассказать о себе)\n"
                 "- Не забудь поставить тег #привет, чтобы твой рассказ не потерялся :)"
        )

def main():
    app = Application.builder().token(TOKEN).build()
    # Обработчик новых участников
    app.add_handler(ChatMemberHandler(welcome, ChatMemberHandler.CHAT_MEMBER))
    print("Бот запущен и готов приветствовать новых участников! 🎉")
    app.run_polling()

if __name__ == "__main__":
    main()
