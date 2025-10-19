import telebot

TOKEN = '8352355965:AAFex_n48G2TqmQ_SamVCjg9w03ZZLdU0XY'
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start_message(message):
    bot.send_message(message.chat.id, 'Привет! Я твой музыкальный бот.')

@bot.message_handler(commands=['mood'])
def mood_step(message):
    bot.send_message(message.chat.id, 'Напиши что угодно — и я пришлю тебе песню для настроения!')
    bot.register_next_step_handler(message, send_mood_song)

def send_mood_song(message):
    with open('song.mp3', 'rb') as audio:
        bot.send_audio(message.chat.id, audio, title='Песня для настроения')

bot.polling(none_stop=True)