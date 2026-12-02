"""Exports expenses.csv to an Excel file with a pivot table (Category x Month) for dashboards."""
import pandas as pd
df = pd.read_csv("expenses.csv", parse_dates=["Date"])
df["Month"] = df["Date"].dt.strftime("%Y-%m")
pivot = df.pivot_table(index="Category", columns="Month", values="Amount", aggfunc="sum", fill_value=0)
with pd.ExcelWriter("expense_report.xlsx") as w:
    df.to_excel(w, sheet_name="Data", index=False)
    pivot.to_excel(w, sheet_name="Pivot")
print("Saved expense_report.xlsx")
