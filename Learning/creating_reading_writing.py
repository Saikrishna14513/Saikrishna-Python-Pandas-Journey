# Creating, Reading and Writing
# Converted from my learning notes into a runnable script.
#
# Getting started with pandas: the first thing to do is import the library.

import pandas as pd

# ---------------------------------------------------------------------------
# Data structures in pandas
#
# There are two main data structures:
#   - DataFrame: a table of rows and columns (multiple Series together)
#   - Series:    a single column of data — like a list, but with an index
# ---------------------------------------------------------------------------

# A simple DataFrame created from a dictionary.
# Keys = column names, values = lists of data.
# By default, pandas assigns row numbers starting from 0.
df = pd.DataFrame({'Yes': [50, 21], 'No': [131, 2]})
print("DataFrame from a dictionary:")
print(df)
# In this example the value 131 is in row 0 under the "No" column,
# and the value 50 is in row 0 under the "Yes" column.

# DataFrames can store different types of data, not just numbers —
# they can also store strings.
reviews = pd.DataFrame({
    'Bob': ['I liked it.', 'It was awful.'],
    'Sue': ['Pretty good.', 'Bland.']
})
print("\nDataFrame with string data:")
print(reviews)

# We can also define our own row labels using the index,
# instead of the default numeric rows.
products = pd.DataFrame({
    'Bob': ['I liked it.', 'It was awful.'],
    'Sue': ['Pretty good.', 'Bland.']
}, index=['Product A', 'Product B'])
print("\nDataFrame with a custom index:")
print(products)

# A Series is a single column of data, with an index.
s = pd.Series([1, 2, 3, 4, 5])
print("\nSeries:")
print(s)

# A Series can also have custom labels and a name.
sales = pd.Series(
    [30, 35, 40],
    index=['2015 Sales', '2016 Sales', '2017 Sales'],
    name='Product A'
)
print("\nNamed Series with custom index:")
print(sales)

# Key idea: a DataFrame is just multiple Series combined together.

# ---------------------------------------------------------------------------
# Reading data from files
#
# In real-world scenarios we usually don't create data manually — we work
# with existing datasets. One of the most common formats is CSV.
#
#   wine_reviews = pd.read_csv("file_path.csv")
#
# Useful first checks after loading a file:
#   wine_reviews.shape   -> (number of rows, number of columns)
#   wine_reviews.head()  -> first few rows, to see structure and columns
#
# If the dataset already has a column that should act as the index:
#   wine_reviews = pd.read_csv("file_path.csv", index_col=0)
# ---------------------------------------------------------------------------

# Writing a DataFrame back out to a CSV file looks like this:
#   df.to_csv("output.csv", index=False)

# ---------------------------------------------------------------------------
# Summary
# - Import pandas using: import pandas as pd
# - DataFrame = table; Series = single column
# - Create data using dictionaries and lists; customise rows with index
# - Load real-world data with read_csv()
# - Explore data using .shape and .head()
# ---------------------------------------------------------------------------
