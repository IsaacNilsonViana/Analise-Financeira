import pandas as pd
import numpy as np
import os
import matplotlib.pyplot as plt

dfExpenses = pd.read_csv('data/Expenses_clean.csv')
dfIncome = pd.read_csv('data/Income_clean.csv')

dfExpenses['type'] = "expenses" #despesas
dfIncome['type'] = "income" #receitas

df = pd.concat([dfExpenses, dfIncome], ignore_index=True)

print(df.info())

df['date_time'] = pd.to_datetime(df['date_time'], errors='coerce')

df.columns =  df.columns.str.lower()

df['month'] = df['date_time'].dt.month
df['year'] = df['date_time'].dt.year

by_category = df.groupby(["category", "type"])["amount"].sum().unstack(fill_value=0)
print(by_category)

by_category.plot(
    kind="bar",
    title="Income vs Expenses per Category"
)

plt.xticks(rotation=45, ha='right')
plt.tight_layout()

plt.show()

plt.show()

by_month = df.groupby(["year", "month", "type"])["amount"].sum().reset_index()
print(by_month)

montly_sum = (df.groupby(["year", "month", "type"])["amount"].sum().unstack(fill_value=0))

montly_sum["balance"] = montly_sum["income"] - montly_sum["expenses"]

print(montly_sum.reset_index())

montly_sum.reset_index().plot(
    x="month",
    y="balance",
    kind="line",
    title="Balance per month"
)

plt.show()