# Expense Tracker CLI 🤑

A command-line expense tracker built with Python and argparse.

## Commands

| Command | Description | Example |
|---------|-------------|---------|
| `add` | Add new expense | `python expense.py add pizza 25` |
| `update` | Update expense | `python expense.py update 1 lunch 30` |
| `delete` | Delete expense | `python expense.py delete 2` |
| `view` | View all expenses | `python expense.py view` |
| `summary` | Total expenses | `python expense.py summary` |
| `month` | Expenses by month | `python expense.py month March` |

## Features
- ✅ JSON file storage
- ✅ Automatic ID management
- ✅ Created/Updated timestamps
- ✅ Month filtering
- ✅ Help menu (`-h`)


python expense.py add coffee 5

Expense Added:👇
ID  Description   Amount      CreatedAt                UpdateAt
8   coffee         $5      05 March 2026, 23:30    05 March 2026, 23:30

https://roadmap.sh/projects/expense-tracker