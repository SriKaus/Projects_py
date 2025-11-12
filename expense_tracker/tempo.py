import os

try:
    os.remove("expenses.db")
    print("Deleted old database successfully.")
except FileNotFoundError:
    print("Database not found, nothing to delete.")