# Student Expense Tracker and Analyser
A command-line Python tool to log daily expenses, analyse them and visualise spending.

## Features
- Add expenses (date, category, amount, note) stored in `expenses.csv`
- Category-wise and weekly summaries with a spending insight
- Bar and line charts saved to `reports/`
- Monthly budget check
- Optional Excel export with a pivot table (`python export_to_excel.py`, needs `openpyxl`)

## Run
```
pip install -r requirements.txt
python tracker.py
```
