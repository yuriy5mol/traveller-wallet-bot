import sqlite3
import datetime

DB_NAME = "travel_wallet.db"

def init_db():
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        
        # Пользователи
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                telegram_id INTEGER UNIQUE NOT NULL,
                username TEXT
            )
        """)
        
        # Путешествия
        # is_active: 1 = текущее активное путешествие, 0 = неактивное
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS trips (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                name TEXT NOT NULL,
                source_currency TEXT NOT NULL,
                target_currency TEXT NOT NULL,
                rate REAL NOT NULL,
                initial_budget REAL NOT NULL,
                current_balance_target REAL NOT NULL,
                is_active BOOLEAN DEFAULT 0,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users (id)
            )
        """)
        
        # Расходы
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS expenses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                trip_id INTEGER NOT NULL,
                amount_target REAL NOT NULL,
                amount_source REAL NOT NULL,
                timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (trip_id) REFERENCES trips (id)
            )
        """)
        conn.commit()

def get_connection():
    return sqlite3.connect(DB_NAME)

def add_user(telegram_id, username=None):
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("INSERT OR IGNORE INTO users (telegram_id, username) VALUES (?, ?)", (telegram_id, username))
        conn.commit()

def get_user_id(telegram_id):
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT id FROM users WHERE telegram_id = ?", (telegram_id,))
        result = cursor.fetchone()
        return result[0] if result else None

# --- Trip Management ---

def create_trip(telegram_id, name, source_curr, target_curr, rate, initial_budget):
    user_id = get_user_id(telegram_id)
    if not user_id:
        add_user(telegram_id)
        user_id = get_user_id(telegram_id)
        
    initial_balance_target = initial_budget * rate # Конвертируем стартовый бюджет в целевую валюту для баланса?
    # Задача говорит: "Бот сам конвертирует её через api... и создаёт стартовый баланс в обеих валютах".
    # Храним баланс в целевой валюте (местной), так как траты будут в ней.
    
    with get_connection() as conn:
        cursor = conn.cursor()
        # Сначала делаем все остальные путешествия неактивными
        cursor.execute("UPDATE trips SET is_active = 0 WHERE user_id = ?", (user_id,))
        
        # Создаем новое
        cursor.execute("""
            INSERT INTO trips (user_id, name, source_currency, target_currency, rate, initial_budget, current_balance_target, is_active)
            VALUES (?, ?, ?, ?, ?, ?, ?, 1)
        """, (user_id, name, source_curr, target_curr, rate, initial_budget, initial_balance_target))
        conn.commit()
        return cursor.lastrowid

def get_active_trip(telegram_id):
    user_id = get_user_id(telegram_id)
    with get_connection() as conn:
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute("""
            SELECT * FROM trips WHERE user_id = ? AND is_active = 1
        """, (user_id,))
        return cursor.fetchone()

def get_user_trips(telegram_id):
    user_id = get_user_id(telegram_id)
    with get_connection() as conn:
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute("""
            SELECT * FROM trips WHERE user_id = ? ORDER BY created_at DESC
        """, (user_id,))
        return cursor.fetchall()

def set_active_trip(telegram_id, trip_id):
    user_id = get_user_id(telegram_id)
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("UPDATE trips SET is_active = 0 WHERE user_id = ?", (user_id,))
        cursor.execute("UPDATE trips SET is_active = 1 WHERE user_id = ? AND id = ?", (user_id, trip_id))
        conn.commit()

# --- Expense Management ---

def add_expense(trip_id, amount_target, amount_source):
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO expenses (trip_id, amount_target, amount_source)
            VALUES (?, ?, ?)
        """, (trip_id, amount_target, amount_source))
        
        # Обновляем баланс
        # Баланс уменьшается на сумму в целевой валюте
        cursor.execute("""
            UPDATE trips SET current_balance_target = current_balance_target - ?
            WHERE id = ?
        """, (amount_target, trip_id))
        conn.commit()

def get_trip_history(trip_id):
    with get_connection() as conn:
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute("""
            SELECT * FROM expenses WHERE trip_id = ? ORDER BY timestamp DESC LIMIT 10
        """, (trip_id,))
        return cursor.fetchall()

def get_trip_total_spent(trip_id):
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            SELECT SUM(amount_target), SUM(amount_source) FROM expenses WHERE trip_id = ?
        """, (trip_id,))
        result = cursor.fetchone()
        return (result[0] or 0.0, result[1] or 0.0)
