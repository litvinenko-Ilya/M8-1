import telebot
import sqlite3
from aiogram import Dispatcher, types

# Замените 'ВАШ_ТОКЕН_БОТА' на токен, который вам дал BotFather
TOKEN = '8104285798:AAG1mAolZGHCq7nk-18mngmoTca_M_OkbeE'

bot = telebot.TeleBot(TOKEN)

# Обработчик команды /start
@bot.message_handler(commands=['start'])
def send_welcome(message):
    # Создаем клавиатуру
    keyboard = types.InlineKeyboardMarkup()
    
    # Создаем кнопки
    btn1 = types.InlineKeyboardButton(text="расписание", callback_data="btn1_data")
    btn2 = types.InlineKeyboardButton(text="помощь", callback_data="btn2_data")
    
    # Соединяем обе кнопки в ОДИН ряд
    keyboard.add(btn1, btn2)
    
    bot.send_message(message.chat.id, "Привет! Выбери кнопку:", reply_markup=keyboard)


# Подключение к базе данных
conn = sqlite3.connect('school.db')
cursor = conn.cursor()

# Создание таблицы для хранения расписания
cursor.execute('''CREATE TABLE IF NOT EXISTS school
                  (id INTEGER PRIMARY KEY AUTOINCREMENT,
                   day TEXT,
                   subject TEXT,
                   time TEXT)''')
conn.commit()



# Обработчик любых текстовых сообщений
@bot.message_handler(func=lambda message: True)
def echo_message(message):
    bot.reply_to(message, f"Ты написал: {message.text}")



# Запуск бота
bot.infinity_polling()
