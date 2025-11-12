import sqlite3

def connect_db():
    return sqlite3.connect('expenses.db')

def create_table():
    with connect_db() as conn:
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS expenses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                category TEXT NOT NULL,
                amount REAL NOT NULL,
                description TEXT,
                date TEXT NOT NULL
            )
        ''')
        conn.commit()

def add_expense(category, amount, description, date):
    with connect_db() as conn:
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO expenses (category, amount, description, date)
            VALUES (?, ?, ?, ?)
        ''', (category, amount, description, date))
        conn.commit()

def get_all_expenses():
    with connect_db() as conn:
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM expenses ORDER BY date DESC')
        return cursor.fetchall()

def get_summary():
    with connect_db() as conn:
        cursor = conn.cursor()
        cursor.execute('''
            SELECT category, SUM(amount) 
            FROM expenses 
            GROUP BY category
        ''')
        return cursor.fetchall()

def delete_expense(expense_id):
    with connect_db() as conn:
        cursor = conn.cursor()
        cursor.execute('DELETE FROM expenses WHERE id = ?', (expense_id,))
        conn.commit()

def get_expense_by_id(expense_id):
    conn = sqlite3.connect('expenses.db')
    cur = conn.cursor()
    cur.execute('SELECT * FROM expenses WHERE id = ?', (expense_id,))
    expense = cur.fetchone()
    conn.close()
    return expense

def update_expense(expense_id, category, amount, description, date):
    with connect_db() as conn:
        cursor = conn.cursor()
        cursor.execute('''
            UPDATE expenses
            SET category = ?, amount = ?, description = ?, date = ?
            WHERE id = ?
        ''', (category, amount, description, date, expense_id))
        conn.commit()
        conn.close()