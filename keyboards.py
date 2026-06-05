from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

# --- Кнопка "Расписание на сегодня" ---
# Создаем отдельную кнопку
btn_today = InlineKeyboardButton(
    text="📅 Расписание на сегодня",
    callback_data="get_schedule_today" # Уникальный идентификатор для обработчика
)

# Создаем клавиатуру и добавляем в нее кнопку
keyboard_today = InlineKeyboardMarkup().add(btn_today)


# --- Кнопка "Расписание на неделю" ---
# Создаем более сложную клавиатуру с несколькими кнопками в ряд
keyboard_week = InlineKeyboardMarkup(row_width=2) # 2 кнопки в одном ряду
keyboard_week.add(
    InlineKeyboardButton(text="Понедельник", callback_data="get_schedule_monday"),
    InlineKeyboardButton(text="Вторник", callback_data="get_schedule_tuesday"),
    InlineKeyboardButton(text="Среда", callback_data="get_schedule_wednesday"),
    InlineKeyboardButton(text="Четверг", callback_data="get_schedule_thursday"),
    InlineKeyboardButton(text="Пятница", callback_data="get_schedule_friday"),
    InlineKeyboardButton(text="Суббота", callback_data="get_schedule_saturday"),
)