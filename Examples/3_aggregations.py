# 3. Aggregations
# THEORY:
# Aggregations are used to perform mathematical calculations on data.
# Common functions: sum(), mean(), max(), min(), count().
# With groupby() we can aggregate per group (e.g. per department).

import pandas as pd

data = {
    'Name': ['John', 'Mary', 'Alex', 'Sara'],
    'Department': ['Sales', 'HR', 'IT', 'Sales'],
    'Salary': [5000, 7000, 6500, 7200]
}

df = pd.DataFrame(data)

# Whole-column calculations
print("Total Salary:", df['Salary'].sum())
print("Average Salary:", df['Salary'].mean())
print("Maximum Salary:", df['Salary'].max())
print("Minimum Salary:", df['Salary'].min())

# Grouped aggregation: average salary per department
print("\nAverage Salary by Department:")
print(df.groupby('Department')['Salary'].mean())

# Grouped aggregation: headcount per department
print("\nEmployee Count by Department:")
print(df.groupby('Department')['Name'].count())
