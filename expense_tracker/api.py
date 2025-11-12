from flask import Flask, request, redirect, render_template
import sqlite3

app = Flask(__name__)



# 🔧 Create table if not exists
def create_table():
    conn = sqlite3.connect('expenses.db')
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
    conn.close()

create_table()

# 📥 Add Expense
@app.route('/add', methods=['POST'])
def add():
    category = request.form['category']
    amount = float(request.form['amount'])
    description = request.form['description']
    date = request.form['date']
    
    conn = sqlite3.connect('expenses.db')
    cursor = conn.cursor()
    cursor.execute('INSERT INTO expenses (category, amount, description, date) VALUES (?, ?, ?, ?)',
                   (category, amount, description, date))
    conn.commit()
    conn.close()
    return redirect('/')

# 🏠 Dashboard
@app.route('/')
def index():
    conn = sqlite3.connect('expenses.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM expenses ORDER BY date DESC')
    expenses = cursor.fetchall()

    cursor.execute('SELECT category, SUM(amount) FROM expenses GROUP BY category')
    summary = cursor.fetchall()

    cursor.execute('SELECT SUM(amount) FROM expenses')
    total = cursor.fetchone()[0] or 0

    conn.close()
    return render_template('index.html', expenses=expenses, summary=summary, total=total)

# 🗑️ Delete
@app.route('/delete/<int:id>')
def delete(id):
    conn = sqlite3.connect('expenses.db')
    cursor = conn.cursor()
    cursor.execute('DELETE FROM expenses WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    return redirect('/')

# ✏️ Edit
@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    if request.method == 'POST':
        category = request.form['category']
        amount = float(request.form['amount'])
        description = request.form['description']
        date = request.form['date']

        conn = sqlite3.connect('expenses.db')
        cursor = conn.cursor()
        cursor.execute('''
            UPDATE expenses
            SET category = ?, amount = ?, description = ?, date = ?
            WHERE id = ?
        ''', (category, amount, description, date, id))
        conn.commit()
        conn.close()
        return redirect('/')
    else:
        conn = sqlite3.connect('expenses.db')
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM expenses WHERE id = ?', (id,))
        expense = cursor.fetchone()
        conn.close()
        return render_template('edit.html', expense=expense)

if __name__ == '__main__':
    app.run(debug=True)
