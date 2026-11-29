# Expense Tracker Agent

A small command-line agent that turns plain sentences into saved expenses. You type something like “spent 450 on groceries,” and [Google Gemini](https://ai.google.dev/) picks a category, writes it to a CSV file, and answers questions about what you have spent.

**Repository:** [github.com/Rajnikant9835/expense_agent](https://github.com/Rajnikant9835/expense_agent)

## Features

- Chat in normal language instead of filling out a form
- Saves each expense with the date, amount, category, and a short note
- Summarizes spending by category
- Uses Indian rupees in replies
- Stores data locally in `expenses.csv` (that file is not committed)

## Requirements

- Python 3.10 or newer
- A free [Gemini API key](https://aistudio.google.com/apikey)

## Setup

```powershell
git clone https://github.com/Rajnikant9835/expense_agent.git
cd expense_agent
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
$env:GEMINI_API_KEY="your-key"
```

On macOS or Linux, activate the environment with `source venv/bin/activate` and set the key with `export GEMINI_API_KEY="your-key"`.

## Usage

```powershell
python expense_agent.py
```

```text
Expense Tracker Agent (Gemini). Type 'quit' to exit.

You: spent 450 on groceries
Agent: Saved 450 rupees under groceries.

You: how much did I spend so far?
Agent: Groceries: 450 rupees.

You: quit
```

Type `quit` or `exit` to stop.

Categories the agent can use: food, groceries, travel, bills, shopping, fun, other.

## How it works

Gemini is given two Python functions:

| Tool | When it is used |
| --- | --- |
| `add_expense` | You mention spending money |
| `get_summary` | You ask for totals |

The Google Gen AI library runs the chosen function and sends the result back to the model, which then writes the reply. Spending is appended to `expenses.csv` in the project folder.

## Project layout

```text
expense_agent/
├── expense_agent.py   # chat loop, tools, and Gemini setup
├── requirements.txt   # google-genai
├── .gitignore         # venv, API key file, and local CSV
└── README.md
```

## License

Released under the [MIT License](LICENSE).
