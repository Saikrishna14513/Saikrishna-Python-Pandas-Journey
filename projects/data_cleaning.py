"""Mini project: end-to-end data cleaning with pandas.

Loads a small (deliberately messy) inline dataset, then:
  1. drops duplicate rows
  2. fixes data types (salary stored as text -> numeric)
  3. handles missing values
  4. standardises text (department names)
  5. prints a groupby summary of the cleaned data

Run:  python projects/data_cleaning.py
"""

import numpy as np
import pandas as pd


def load_raw_data() -> pd.DataFrame:
    """Return the raw, messy dataset."""
    return pd.DataFrame({
        'Name': ['John', 'Mary', 'Alex', 'Sara', 'John', 'Tom'],
        'Department': ['sales', 'HR', 'IT', 'Sales', 'sales', None],
        'Salary': ['5000', '7000', '6500', '7200', '5000', 'not recorded'],
        'Join_Date': ['2023-01-15', '2022-06-01', '2023-03-20',
                      '2021-11-05', '2023-01-15', '2024-02-10'],
    })


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """Clean the raw dataset and return the tidy result."""
    df = df.copy()

    # 1. Drop exact duplicate rows (the repeated 'John' row)
    df = df.drop_duplicates()

    # 2. Fix types: 'not recorded' -> NaN, then convert Salary to numeric
    df['Salary'] = pd.to_numeric(df['Salary'], errors='coerce')
    df['Join_Date'] = pd.to_datetime(df['Join_Date'])

    # 3. Handle missing values:
    #    - unknown department -> 'Unknown'
    #    - missing salary -> median salary
    df['Department'] = df['Department'].fillna('Unknown')
    df['Salary'] = df['Salary'].fillna(df['Salary'].median())

    # 4. Standardise text: consistent capitalisation for departments
    df['Department'] = df['Department'].str.title()

    return df


def main() -> None:
    raw = load_raw_data()
    print("Raw data:")
    print(raw)

    cleaned = clean_data(raw)
    print("\nCleaned data:")
    print(cleaned)

    print("\nAverage salary by department:")
    summary = cleaned.groupby('Department')['Salary'].agg(['count', 'mean'])
    print(summary)


if __name__ == '__main__':
    main()
