import telebot
from config import TELEGRAM_TOKEN, OPENAI_API_KEY
import users
from openai import OpenAI
from config import OPENAI_API_KEY

client = OpenAI(api_key=OPENAI_API_KEY)

bot = telebot.TeleBot(TELEGRAM_TOKEN)



@bot.message_handler(commands=['site'])
def generate_site(message):
    users.create(
        telegram_id=message.chat.id,
        username=message.from_user.username,
        first_name=message.from_user.first_name,
        last_name=message.from_user.last_name,
    )

    prompt = message.text.replace("/site", "").strip()
    if not prompt:
        bot.send_message(message.chat.id, " Используй: /site 3D куб")
        return

    bot.send_chat_action(message.chat.id, "typing")

    ai_prompt = f"""
Сгенерируй ОДИН HTML файл.
Используй Three.js через CDN.
Создай 3D сцену по запросу: {prompt}

Требования:
- камера
- освещение
- анимация вращения
- черный фон
- комментарии в коде
Верни ТОЛЬКО HTML код.
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": ai_prompt}
        ],
        temperature=0.7
    )

    html_code = response.choices[0].message.content

    with open("site.html", "w", encoding="utf-8") as f:
        f.write(html_code)

    bot.send_document(message.chat.id, open("site.html", "rb"))


@bot.message_handler(func=lambda message: True)
def chat(message):
    reply = "🤖 Напиши /site и что создать\nПример: /site вращающийся 3D куб"
    bot.send_message(message.chat.id, reply)


print("Бот запущен...")
bot.infinity_polling()