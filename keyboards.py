from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton

# Главное меню
main_menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Создать новое путешествие")],
        [KeyboardButton(text="Мои путешествия"), KeyboardButton(text="Баланс")],
        [KeyboardButton(text="История расходов"), KeyboardButton(text="Изменить курс")]
    ],
    resize_keyboard=True
)

# Подтверждение расхода
def get_expense_confirm_keyboard(amount_source, amount_target, currency_source, currency_target):
    # Callback data format: confirm_expense:<action>:<amount_target>
    # action: yes/no
    # We might need to store temp data in FSM, so callback can be simpler
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="✅ Да, записать", callback_data="confirm_expense:yes"),
            InlineKeyboardButton(text="❌ Нет", callback_data="confirm_expense:no")
        ]
    ])
    return keyboard

# Выбор путешествия
def get_trips_keyboard(trips):
    # trips: list of sqlite3.Row or dict-like objects with 'id' and 'name'
    buttons = []
    for trip in trips:
        text = f"{trip['name']} ({trip['source_currency']} -> {trip['target_currency']})"
        if trip['is_active']:
            text = "✅ " + text
        buttons.append([InlineKeyboardButton(text=text, callback_data=f"select_trip:{trip['id']}")])
    
    return InlineKeyboardMarkup(inline_keyboard=buttons)

# Подтверждение курса при создании
def get_rate_confirm_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="✅ Курс подходит", callback_data="rate_confirm:yes")],
        [InlineKeyboardButton(text="❌ Ввести свой курс", callback_data="rate_confirm:no")]
    ])

# Выбор варианта обновления курса
def get_update_rate_keyboard(api_rate=None):
    keyboard = []
    if api_rate:
        keyboard.append([InlineKeyboardButton(text=f"🔄 Использовать API: {api_rate}", callback_data="update_rate:api")])
    
    keyboard.append([InlineKeyboardButton(text="✍️ Ввести вручную", callback_data="update_rate:manual")])
    keyboard.append([InlineKeyboardButton(text="🔙 Отмена", callback_data="update_rate:cancel")])
    
    return InlineKeyboardMarkup(inline_keyboard=keyboard)
