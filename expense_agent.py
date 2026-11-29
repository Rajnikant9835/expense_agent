"""
Expense Tracker Agent - Google Gemini version (beginner)

You type normal sentences like:
    "spent 450 on groceries"
    "how much did I spend so far?"
Gemini decides which tool to use and saves/reads a CSV file.

Setup:
    pip install google-genai
    Get a free key at https://aistudio.google.com  ->  "Get API key"
    PowerShell:  $env:GEMINI_API_KEY="your-key"
Run:
    python expense_agent_gemini.py
"""

import csv
import json
import os
from datetime import date

from google import genai
from google.genai import types

client = genai.Client()  # reads GEMINI_API_KEY from your terminal automatically
MODEL = "gemini-3.5-flash"  # if you get "model not found", check the name in AI Studio
FILE = "expenses.csv"


# ---------- 1. THE TOOLS (the agent's "hands") ----------
# Gemini reads the function name, the type hints and the docstring
# to understand what each tool does. So keep them clear.

def add_expense(amount: float, category: str, note: str = "") -> str:
    """Save a new expense. Use when the user says they spent money.

    Args:
        amount: Money spent, as a number.
        category: One of food, groceries, travel, bills, shopping, fun, other.
        note: Short detail about the expense.
    """
    is_new_file = not os.path.exists(FILE)
    with open(FILE, "a", newline="") as f:
        writer = csv.writer(f)
        if is_new_file:
            writer.writerow(["date", "amount", "category", "note"])
        writer.writerow([date.today().isoformat(), amount, category, note])
    return f"Saved: {amount} in category '{category}'"


def get_summary() -> str:
    """Get total spending per category. Use when the user asks about totals."""
    if not os.path.exists(FILE):
        return "No expenses yet."
    totals = {}
    with open(FILE) as f:
        for row in csv.DictReader(f):
            cat = row["category"]
            totals[cat] = totals.get(cat, 0) + float(row["amount"])
    return json.dumps(totals)


# ---------- 2. TELL GEMINI ABOUT THE TOOLS + RULES ----------

SYSTEM = (
    "You are a friendly expense tracker. When the user mentions spending money, "
    "pick the best category and save it with add_expense. When they ask how much "
    "they spent, use get_summary. Keep replies short. Currency is Indian rupees."
)

config = types.GenerateContentConfig(
    system_instruction=SYSTEM,
    tools=[add_expense, get_summary],  # pass the Python functions directly
    # Safety: Gemini may call tools at most 5 times per message
    automatic_function_calling=types.AutomaticFunctionCallingConfig(
        maximum_remote_calls=5
    ),
)

# A chat object remembers the conversation for you
chat = client.chats.create(model=MODEL, config=config)


# ---------- 3. CHAT WITH IT ----------
# The agent loop (think -> call tool -> read result -> answer) runs inside
# chat.send_message(). The library runs your tools automatically.

if __name__ == "__main__":
    print("Expense Tracker Agent (Gemini). Type 'quit' to exit.")
    while True:
        text = input("\nYou: ")
        if text.lower() in ("quit", "exit"):
            break
        try:
            response = chat.send_message(text)
            print("Agent:", response.text)
        except Exception as e:
            print("Error:", e)