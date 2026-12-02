# Saikrishna-Python-Pandas-Journey

# Python Pandas Learning Journey

This repository documents my journey of learning Python Pandas for Data Analyst roles.
It includes key concepts, practical examples, and mini projects.

---

## 📌 Topics Covered

### 1. Loading Data
- `pd.read_csv`, `pd.read_excel`
- Inspecting data using `head()`, `tail()`, `info()`

### 2. Basic DataFrame Operations
- Viewing columns, selecting rows, slicing
- Adding or dropping columns

### 3. Filtering & Sorting
- Filtering rows with conditions
- Sorting by one or multiple columns

### 4. Aggregations
- Using `groupby()`, `sum()`, `mean()`, `count()`

### 5. Merging & Joining
- Combine data from multiple DataFrames using `merge()`

### 6. Applying Functions & Lambda
- Apply functions to columns or rows
- Use `lambda` for simple calculations

### 7. Missing Data
- Detect missing values with `isna()`
- Handle them with `fillna()` and `dropna()`

---

## 📂 File Index

**Examples/** — one runnable script per topic
| File | Topic |
| --- | --- |
| `1_loading_data.py` | Loading Data |
| `2b_basic_operations.py` | Basic DataFrame Operations |
| `2_filtering_sorting.py` | Filtering & Sorting |
| `3_aggregations.py` | Aggregations |
| `4_merging.py` | Merging & Joining |
| `5_applying_lambda.py` | Applying Functions & Lambda |
| `6_missing_data.py` | Missing Data |

**Learning/**
| File | Contents |
| --- | --- |
| `creating_reading_writing.py` | DataFrame & Series basics, creating data, reading/writing CSV files |

**projects/**
| File | Contents |
| --- | --- |
| `data_cleaning.py` | Mini project: end-to-end cleaning of a small messy dataset (duplicates, type fixes, missing values, groupby summary) |

---

## ▶️ How to Run

Requires Python 3 with pandas (and numpy):

```bash
pip install pandas numpy
python Examples/1_loading_data.py
python projects/data_cleaning.py
```

Every example is self-contained — it builds a small dataset inline and prints its output, so the files can be run in any order.

---

##  Goal
To master Python Pandas for data manipulation and analysis on real datasets.

---

## 👨‍💻 Author
Saikrishna Oruganti
