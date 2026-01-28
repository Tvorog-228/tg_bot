import telebot
from google import genai

API_BOT= ''
client = genai.Client(api_key="")

bot=telebot.TeleBot(API_BOT)

user_chats={}

@bot.message_handler(commands=['start', 'hello'])
def send_welcome(message):
    bot.reply_to(message, "¡Hola! Soy tu asistente IA con Gemma-3. ¿En qué puedo ayudarte?")


@bot.message_handler(func=lambda msg: True)
def ai_reply(message):
    bot.send_chat_action(message.chat.id, 'typing')
    user_id=message.from_user.id

    try:
        if user_id not in user_chats:
            user_chats[user_id] = client.chats.create(model="gemma-3-12b-it")

        response = user_chats[user_id].send_message(message.text)

        bot.reply_to(message, response.text)
    except Exception as e:
        print(f"error: {e}")
        bot.reply_to(message, "Ups, he tenido un pequeño error al procesar eso. ¿Podrías repetir?")



if __name__ == '__main__':
    print("Bot encendido...")
    bot.infinity_polling()

