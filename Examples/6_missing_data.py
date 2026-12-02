# 6. Missing Data
# THEORY:
# Missing data is common in real-world datasets.
# We detect it with isna() and handle it using fillna() or dropna().

import pandas as pd
import numpy as np

data = {
    'Name': ['John', 'Mary', 'Alex'],
    'Salary': [5000, np.nan, 6500]
}

df = pd.DataFrame(data)

print("Original Data:")
print(df)

# Count missing values per column
print("\nMissing values per column:")
print(df.isna().sum())

# Filling missing values with the column mean
df['Salary'] = df['Salary'].fillna(df['Salary'].mean())

print("\nAfter Filling Missing Values:")
print(df)
