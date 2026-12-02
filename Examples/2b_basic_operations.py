# 2b. Basic DataFrame Operations
# THEORY:
# Everyday operations for exploring and reshaping a DataFrame:
# selecting columns, viewing rows, checking structure and summary
# statistics, and adding or dropping columns.

import pandas as pd

data = {
    'Name': ['John', 'Mary', 'Alex', 'Sara'],
    'Department': ['Sales', 'HR', 'IT', 'Sales'],
    'Salary': [5000, 7000, 6500, 7200]
}

df = pd.DataFrame(data)

# Selecting a single column (returns a Series)
print("Names column:")
print(df['Name'])

# Selecting multiple columns (returns a DataFrame)
print("\nName and Salary columns:")
print(df[['Name', 'Salary']])

# Viewing the first / last rows
print("\nFirst 2 rows:")
print(df.head(2))

print("\nLast 2 rows:")
print(df.tail(2))

# Structure of the DataFrame (columns, types, non-null counts)
print("\nDataFrame info:")
print(df.info())

# Summary statistics for numeric columns
print("\nSummary statistics:")
print(df.describe())

# Adding a new column (10% bonus on salary)
df['Bonus'] = df['Salary'] * 0.10
print("\nAfter adding a Bonus column:")
print(df)

# Dropping a column
df = df.drop(columns=['Bonus'])
print("\nAfter dropping the Bonus column:")
print(df)
