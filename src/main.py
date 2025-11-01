import pandas as pd
import sys
import converter
csv_path = sys.argv[0]
# csv_path = "/home/oscar/Documents/Lunar.csv"
month_col = "Month"
date_col = "Date"
amount_col = "Amount"
df = pd.read_csv(csv_path, encoding="utf-8-sig")

df = df.drop(columns=["Time", "Date of posting", "Time of posting", "Message", "Transaction type", "Card info", "Sender", "Receiver", "Note", "Category", "Balance", "Currency"])


df[date_col] = pd.to_datetime(df[date_col], format="%Y-%m-%d")

df[month_col] = df[date_col].dt.to_period("M")
df[amount_col] = df[amount_col].apply(converter.to_float)


monthly_totals = df[df[amount_col] < 0].groupby(month_col)[amount_col].sum().abs()

print("Expense per month:")
print(monthly_totals)
