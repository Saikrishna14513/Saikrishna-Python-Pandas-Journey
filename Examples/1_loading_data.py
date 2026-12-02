# 1. Loading Data
# THEORY:
# Pandas is used to work with structured data (tables, like Excel sheets).
# We load data into a DataFrame — the main pandas data structure.
#
# In real projects you usually load from a file:
#   df = pd.read_csv("data.csv")
#   df = pd.read_excel("data.xlsx")
# Here we create a small DataFrame manually so the example runs anywhere.

import pandas as pd

# Creating a DataFrame manually (like loading data)
data = {
    'Name': ['John', 'Mary', 'Alex'],
    'Salary': [5000, 7000, 6500]
}

df = pd.DataFrame(data)

print("Data Loaded:")
print(df)

# Quick inspection helpers used right after loading any dataset
print("\nFirst 2 rows:")
print(df.head(2))

print("\nDataset info:")
print(df.info())
