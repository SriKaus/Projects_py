# 💰 Personal Expense Tracker (Flask + SQLite)

A simple yet powerful **Expense Tracker Web Application** built using **Flask** and **SQLite**.  
This project helps users manage, view, and analyze their daily expenses with both **web** and **CLI** interfaces.

---

## 🚀 Features

- 📥 Add, edit, and delete expenses  
- 📊 View total spending and category-wise summary  
- 🧠 Built-in SQLite database for local storage  
- 🌐 Flask-based web dashboard  
- 💻 Command-Line Interface (CLI) mode  
- 🧪 API testing with `requests` module  
- ☁️ Deployable on AWS EC2

---

## 🏗️ Tech Stack

| Category | Technology |
|-----------|-------------|
| **Backend** | Python, Flask |
| **Database** | SQLite |
| **Frontend** | HTML (Jinja templates) |
| **Testing** | Requests |
| **Deployment** | AWS EC2 (optional) |

---

## 📂 Folder Structure

expense-tracker/
├── api.py # Flask web app (main backend)
├── db.py # Database operations using SQLite
├── main.py # CLI-based expense tracker
├── tempo.py # Utility script to reset DB
├── test_api.py # API endpoint test
├── templates/ # HTML templates (index.html, edit.html)
└── expenses.db # SQLite database file


---

## ⚙️ Installation & Setup

### 1️⃣ Clone the repository
```bash
git clone /c/Users/KAUSTUBH/repos/Projects_py
cd expense-tracker

2️⃣ Create a virtual environment
python -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate

3️⃣ Install dependencies
pip install -r requirements.txt

If you don’t have requirements.txt, install manually:

pip install flask requests

▶️ Run the App
🧠 Option 1: Command-Line Mode
python main.py

🌐 Option 2: Flask Web Dashboard
python api.py


Then open your browser and visit:

http://127.0.0.1:5000
Testing API

You can test the API endpoints using test_api.py:

python test_api.py

🧩 Future Enhancements

Add user authentication (login/signup)

Export expenses to Excel or CSV

Add data visualization (pie/bar charts)

Deploy using Gunicorn + Nginx for production

👨‍💻 Author

Kaustubh P S
📍 Cloud & DevOps Enthusiast | Python Developer
🔗 Github:https://github.com/SriKaus/SriKaus
 
