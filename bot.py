import asyncio
import logging
import os
import sys

from aiogram import Bot, Dispatcher, F, types
from aiogram.types import ReplyKeyboardRemove, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.filters import Command, StateFilter
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.storage.memory import MemoryStorage
from dotenv import load_dotenv

import db
import keyboards as kb
import currency_api
import countries

# Настройка логирования
logging.basicConfig(level=logging.INFO)

# Загрузка переменных окружения
load_dotenv()
TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")

if not TELEGRAM_TOKEN:
    logging.error("TELEGRAM_TOKEN is not set in environment variables.")
    sys.exit(1)

# Инициализация бота
bot = Bot(token=TELEGRAM_TOKEN)
dp = Dispatcher(storage=MemoryStorage())

# Инициализация БД
db.init_db()

# --- FSM States ---
class NewTrip(StatesGroup):
    waiting_for_origin = State()      # Ввод страны отправления
    waiting_for_destination = State() # Ввод страны назначения
    confirm_currencies = State()      # Подтверждение 
    fetching_rate = State()
    confirm_rate = State()
    manual_rate = State()
    manual_rate_update = State()
    waiting_for_budget = State()

class Expense(StatesGroup):
    confirming = State()

# --- Handlers ---

@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    db.add_user(message.from_user.id, message.from_user.username)
    await message.answer(
        "Привет! Я бот-кошелек для путешествий.\n"
        "Я помогу тебе следить за расходами в поездки.\n"
        "Для начала создай новое путешествие!",
        reply_markup=kb.main_menu
    )

# --- Создание путешествия ---

@dp.message(F.text == "Создать новое путешествие")
@dp.message(Command("newtrip"))
async def start_new_trip(message: types.Message, state: FSMContext):
    await state.set_state(NewTrip.waiting_for_origin)
    await message.answer(
        "Из какой страны вы выезжаете? (Домашняя валюта)\n"
        "Например: `Россия` или `США`.",
        parse_mode="Markdown",
        reply_markup=ReplyKeyboardRemove() # Убираем меню временно, чтобы не мешало
    )

@dp.message(NewTrip.waiting_for_origin)
async def process_origin(message: types.Message, state: FSMContext):
    country = message.text.strip()
    currency = countries.get_currency_by_country(country)
    
    if not currency:
        await message.answer(f"Не удалось определить валюту для '{country}'. Попробуйте ввести код валюты (например RUB) или название страны на английском.")
        return

    await state.update_data(origin_country=country, source_currency=currency)
    await message.answer(f"Отлично, ваша базовая валюта: **{currency}**.\n\nКуда вы направляетесь? (Страна назначения)", parse_mode="Markdown")
    await state.set_state(NewTrip.waiting_for_destination)

@dp.message(NewTrip.waiting_for_destination)
async def process_destination(message: types.Message, state: FSMContext):
    country = message.text.strip()
    currency = countries.get_currency_by_country(country)
    
    if not currency:
        await message.answer(f"Не удалось определить валюту для '{country}'. Попробуйте еще раз.")
        return

    data = await state.get_data()
    source_curr = data['source_currency']
    
    await state.update_data(destination_country=country, target_currency=currency)
    
    # Подтверждение валют
    await message.answer(
        f"Проверьте настройки:\n"
        f"🛫 Выезд: **{data['origin_country']}** ({source_curr})\n"
        f"🛬 Прибытие: **{country}** ({currency})\n\n"
        f"Все верно?",
        parse_mode="Markdown",
        reply_markup=InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text="✅ Да, ищем курс", callback_data="currencies_ok")],
            [InlineKeyboardButton(text="❌ Нет, начать заново", callback_data="currencies_reset")]
        ])
    )
    await state.set_state(NewTrip.confirm_currencies)

@dp.callback_query(NewTrip.confirm_currencies)
async def confirm_currencies_handler(callback: types.CallbackQuery, state: FSMContext):
    if callback.data == "currencies_reset":
        await callback.message.edit_text("Хорошо, давайте начнем сначала.")
        await start_new_trip(callback.message, state)
        return

    data = await state.get_data()
    source = data['source_currency']
    target = data['target_currency']
    
    wait_msg = await callback.message.edit_text(f"Ищу курс {source} -> {target}...")
    
    try:
        data_api = currency_api.get_current_rates(source, [target])
        
        if not isinstance(data_api, dict):
             logging.error(f"API returned unexpected type: {type(data_api)} -> {data_api}")
             await wait_msg.edit_text("Ошибка API: некорректный ответ сервера.")
             return
             
        if not data_api.get("success"):
            error_info = data_api.get("error", {})
            logging.error(f"API Success False: {data_api}")
            # Check for common errors like restricted plan
            if error_info.get("code") == 105: # Access Restricted (Base Currency)
                await wait_msg.edit_text(f"API не поддерживает смену базовой валюты с USD/EUR на {source} (Ограничение тарифа).")
            else:
                await wait_msg.edit_text(f"Ошибка API: {error_info.get('info', 'Неизвестная ошибка')}")
            return
            
        quote_key = f"{source}{target}"
        rate = data_api.get("quotes", {}).get(quote_key)
        
        if rate is None:
             await wait_msg.edit_text(f"Курс для пары {source} -> {target} не найден.")
             return
             
        await state.update_data(
            source=source, 
            target=target, 
            api_rate=rate, 
            trip_name=f"Путешествие в {data['destination_country']}"
        )
        
        await wait_msg.delete()
        await callback.message.answer(
            f"Текущий курс: 1 {source} = {rate} {target}.\n"
            "Этот курс пойдет для расчетов?",
            reply_markup=kb.get_rate_confirm_keyboard()
        )
        await state.set_state(NewTrip.confirm_rate)
        
    except Exception as e:
        logging.error(f"API Error: {e}")
        await wait_msg.edit_text("Произошла системная ошибка.")

@dp.callback_query(NewTrip.confirm_rate)
async def rate_confirmed(callback: types.CallbackQuery, state: FSMContext):
    action = callback.data.split(":")[1]
    if action == "yes":
        data = await state.get_data()
        await state.update_data(final_rate=data['api_rate'])
        await callback.message.edit_text("✅ Курс принят.")
        await ask_budget(callback.message, state)
    else:
        await callback.message.edit_text("Введите ваш курс обмена (числом). Сколько единиц целевой валюты дают за 1 единицу вашей валюты?")
        await state.set_state(NewTrip.manual_rate)
    await callback.answer()

@dp.message(NewTrip.manual_rate)
async def process_manual_rate(message: types.Message, state: FSMContext):
    try:
        rate = float(message.text.replace(",", "."))
        if rate <= 0:
            raise ValueError
        await state.update_data(final_rate=rate)
        await ask_budget(message, state)
    except ValueError:
        await message.answer("Пожалуйста, введите корректное число.")

async def ask_budget(message: types.Message, state: FSMContext):
    data = await state.get_data()
    source = data['source']
    await message.answer(
        f"Сколько у вас денег с собой в **{source}**? (Стартовый бюджет).\n"
        f"Я переведу их в валюту назначения по выбранному курсу.",
        parse_mode="Markdown"
    )
    await state.set_state(NewTrip.waiting_for_budget)

@dp.message(NewTrip.waiting_for_budget)
async def process_budget(message: types.Message, state: FSMContext):
    try:
        budget = float(message.text.replace(",", "."))
        data = await state.get_data()
        
        # Создаем путешествие в БД
        trip_id = db.create_trip(
            message.from_user.id,
            data['trip_name'],
            data['source'],
            data['target'],
            data['final_rate'],
            budget
        )
        
        # Расчет начального баланса
        target_balance = budget * data['final_rate']
        
        await message.answer(
            f"🎉 **Путешествие создано!**\n\n"
            f"💰 Ваш бюджет: `{budget:,.2f}` {data['source']} ➡️ `{target_balance:,.2f}` {data['target']}\n"
            f"Теперь пишите суммы трат (в {data['target']}), и я буду их вычитать. 👇",
            reply_markup=kb.main_menu
        )
        await state.clear()
        
    except ValueError:
         await message.answer("Пожалуйста, введите корректное число.")

# --- Управление расходами ---

@dp.message(StateFilter(None), lambda msg: msg.text and msg.text.replace(",", "").replace(".", "").isdigit())
async def process_potential_expense(message: types.Message, state: FSMContext):
    # Проверка на активное путешествие
    trip = db.get_active_trip(message.from_user.id)
    if not trip:
        await message.answer("Нет активного путешествия. Создайте новое через меню.")
        return
        
    try:
        amount_target = float(message.text.replace(",", "."))
    except ValueError:
        return # Игнорируем, если не число
        
    # Считаем в домашней валюте (обратный курс)
    # rate = Target / Source.  Source = Target / rate
    amount_source = amount_target / trip['rate']
    
    await state.set_state(Expense.confirming)
    await state.update_data(
        trip_id=trip['id'],
        amount_target=amount_target,
        amount_source=amount_source,
        currency_target=trip['target_currency'],
        currency_source=trip['source_currency']
    )
    
    await message.answer(
        f"💸 **Новый расход**\n"
        f"`{amount_target:,.2f}` {trip['target_currency']} ≈ `{amount_source:,.2f}` {trip['source_currency']}\n"
        "Учесть как расход? 👇",
        reply_markup=kb.get_expense_confirm_keyboard(amount_source, amount_target, trip['source_currency'], trip['target_currency'])
    )

@dp.callback_query(Expense.confirming)
async def expense_confirmed(callback: types.CallbackQuery, state: FSMContext):
    data = await state.get_data()
    if not data:
        await callback.answer("Данные устарели", show_alert=True)
        return

    action = callback.data.split(":")[1]
    
    if action == "yes":
        db.add_expense(data['trip_id'], data['amount_target'], data['amount_source'])
        
        # Получаем обновленный баланс
        trip = db.get_active_trip(callback.from_user.id)
        current_balance = trip['current_balance_target']
        current_balance_source = current_balance / trip['rate']
        
        await callback.message.edit_text(
            f"✅ Расход записан: -{data['amount_target']} {data['currency_target']}\n"
            f"Остаток: {current_balance:.2f} {data['currency_target']} "
            f"({current_balance_source:.0f} {data['currency_source']})"
        )
    else:
        await callback.message.edit_text("❌ Расход отменен.")
        
    await state.clear()
    await callback.answer()

# --- Другие функции ---

@dp.message(F.text == "Баланс")
@dp.message(Command("balance"))
async def show_balance(message: types.Message):
    trip = db.get_active_trip(message.from_user.id)
    if not trip:
        await message.answer("Нет активного путешествия.")
        return
        
    current_balance = trip['current_balance_target']
    current_balance_source = current_balance / trip['rate']
    
    await message.answer(
        f"💼 **{trip['name']}**\n"
        f"Остаток: **{current_balance:.2f} {trip['target_currency']}**\n"
        f"(~ {current_balance_source:.2f} {trip['source_currency']})",
        parse_mode="Markdown"
    )

@dp.message(F.text == "Мои путешествия")
@dp.message(Command("switch"))
async def list_trips(message: types.Message):
    trips = db.get_user_trips(message.from_user.id)
    if not trips:
        await message.answer("У вас пока нет путешествий.")
        return
        
    await message.answer("Выберите путешествие, чтобы сделать его активным:", reply_markup=kb.get_trips_keyboard(trips))

@dp.callback_query(F.data.startswith("select_trip:"))
async def select_trip(callback: types.CallbackQuery):
    trip_id = int(callback.data.split(":")[1])
    db.set_active_trip(callback.from_user.id, trip_id)
    await callback.message.edit_text("✅ Активное путешествие обновлено.")
    await callback.answer()

@dp.message(F.text == "История расходов")
@dp.message(Command("history"))
async def show_history(message: types.Message):
    trip = db.get_active_trip(message.from_user.id)
    if not trip:
        await message.answer("Нет активного путешествия.")
        return

    expenses = db.get_trip_history(trip['id'])
    total_target, total_source = db.get_trip_total_spent(trip['id'])
    
    if not expenses:
        await message.answer("История расходов пуста.")
        return
        
    text = f"📜 **История расходов** ({trip['target_currency']}):\n"
    for ex in expenses:
        date_str = ex['timestamp'][:16] # Обрезаем секунды
        text += f"• `{ex['amount_target']:,.2f}` {trip['target_currency']} (~`{ex['amount_source']:,.2f}` {trip['source_currency']}) — {date_str}\n"
    
    text += "\n" + "_"*20 + "\n"
    text += f"∑ **Всего потрачено:**\n`{total_target:,.2f}` {trip['target_currency']}\n(~`{total_source:,.2f}` {trip['source_currency']})"
        
    await message.answer(text, parse_mode="Markdown")

async def main():
    await dp.start_polling(bot)


@dp.message(F.text == "Изменить курс")
@dp.message(Command("setrate"))
async def change_rate_start(message: types.Message, state: FSMContext):
    trip = db.get_active_trip(message.from_user.id)
    if not trip:
        await message.answer("Нет активного путешествия.")
        return
        
    await message.answer(
        f"Текущий курс: 1 {trip['source_currency']} = `{trip['rate']}` {trip['target_currency']}.\n"
        "Я могу обновить курс через API или вы можете ввести его вручную.",
        parse_mode="Markdown"
    )
    
    # Пытаемся получить курс API
    api_rate = None
    try:
        data_api = currency_api.get_current_rates(trip['source_currency'], [trip['target_currency']])
        if isinstance(data_api, dict) and data_api.get("success"):
            quotes = data_api.get("quotes", {})
            quote_key = f"{trip['source_currency']}{trip['target_currency']}"
            api_rate = quotes.get(quote_key)
    except Exception as e:
        logging.error(f"Error fetching rate for update: {e}")
        
    await message.answer(
        "Выберите действие:",
        reply_markup=kb.get_update_rate_keyboard(api_rate)
    )
    
    # Сохраняем api_rate во временном хранилище, если нужно, или просто передаем в клавиатуру
    if api_rate:
        await state.update_data(temp_api_rate=api_rate)
        
    # Мы пока не ставим состояние manual_rate_update, ждем выбора кнопки
    # Но чтобы фильтр работал корректно, можно поставить промежуточное состояние или просто ждать callback
    # Давайте используем состояние выбора
    await state.set_state(NewTrip.manual_rate_update)

@dp.callback_query(NewTrip.manual_rate_update, F.data.startswith("update_rate:"))
async def process_rate_choice(callback: types.CallbackQuery, state: FSMContext):
    action = callback.data.split(":")[1]
    
    if action == "cancel":
        await callback.message.edit_text("❌ Изменение курса отменено.")
        await state.clear()
        
    elif action == "api":
        data = await state.get_data()
        new_rate = data.get('temp_api_rate')
        if new_rate:
            await update_trip_rate(callback.message, state, callback.from_user.id, new_rate, message_to_edit=callback.message)
        else:
            await callback.message.edit_text("Ошибка: не удалось найти курс API.")
            await state.clear()
            
    elif action == "manual":
        await callback.message.edit_text("Введите новый курс (число):")
        
    await callback.answer()

@dp.message(NewTrip.manual_rate_update)
async def process_rate_update_text(message: types.Message, state: FSMContext):
    try:
        new_rate = float(message.text.replace(",", "."))
        if new_rate <= 0:
            raise ValueError
            
        await update_trip_rate(message, state, message.from_user.id, new_rate)
        
    except ValueError:
        await message.answer("Пожалуйста, введите корректное число.")

async def update_trip_rate(message: types.Message, state: FSMContext, user_id, new_rate, message_to_edit: types.Message = None):
    trip = db.get_active_trip(user_id)
    if trip:
       with db.get_connection() as conn:
           cursor = conn.cursor()
           cursor.execute("UPDATE trips SET rate = ? WHERE id = ?", (new_rate, trip['id']))
           conn.commit()
       
       text = f"✅ Курс обновлен: 1 {trip['source_currency']} = {new_rate} {trip['target_currency']}"
       
       if message_to_edit:
           await message_to_edit.edit_text(text)
       else:
           await message.answer(text)
    else:
       await message.answer("Ошибка: путешествие не найдено.")
       
    await state.clear()

if __name__ == "__main__":
    if sys.platform == "win32":
        asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
    asyncio.run(main())
