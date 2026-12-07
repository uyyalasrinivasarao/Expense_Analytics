# Expense_Analytics

---

# 1. Project Overview

This project focuses on cleaning and analyzing fictional college club expense data using Python. It identifies duplicate transactions, handles missing values, calculates category-wise expenses, and visualizes the results using a bar chart.

# 2. Objective

- Clean the expense dataset.
- Identify and remove duplicate transactions.
- Handle missing expense amounts.
- Calculate total expenses for each category.
- Generate a labelled bar chart for visualization.

# 3. Technologies Used

- **Python** – Main programming language.
- **NumPy** – Numerical operations.
- **Pandas** – Data cleaning and analysis.
- **Matplotlib** – Data visualization.

# 4. Project Files

| File Name | Description |
|---|---|
| `expenses.csv` | Original expense dataset |
| `expense_analysis.py` | Python source code |
| `clean.csv` | Cleaned expense dataset |
| `category_totals.png` | Category-wise expense bar chart |
| `README.md` | Project documentation |

# 5. Implementation Steps

1. Load the original expense CSV file using Pandas.
2. Check the number of records and missing values.
3. Convert expense amounts into numeric format.
4. Identify and remove duplicate transaction IDs.
5. Replace missing amounts using the median.
6. Save the cleaned dataset as `clean.csv`.
7. Calculate category-wise totals using `groupby()`.
8. Generate and save a labelled bar chart using Matplotlib.

# 6. Duplicate Identification

Transaction ID `T01` appeared twice in the original dataset. The `drop_duplicates()` function was used to remove the repeated transaction while preserving the first occurrence.

Different transaction IDs with the same expense amount were retained because they represent separate valid transactions.

# 7. Testing

- **Normal Case:** Verified duplicate removal, missing-value handling, category totals, and chart generation.
- **Boundary Case:** Tested an empty dataset and a dataset with all expense amounts missing to check error handling.

# 8. Observations

- Duplicate transactions were removed.
- Missing amounts were replaced using the median.
- Category-wise expense totals were calculated.
- A bar chart was generated to compare expenses across categories.

# 9. Limitations

- The dataset contains fictional expense records.
- Missing amounts are estimated using the median and are not verified accounting values.
- Results depend on the quality and correctness of the input data.

# 10. Installation and Execution

**Install the required libraries:**

```bash
pip install numpy pandas matplotlib
```

**Run the Python script:**

```bash
python expense_analysis.py
```

# 11. Expected Outputs

After successful execution, the following files are generated:

- `clean.csv` – Cleaned expense dataset.
- `category_totals.png` – Category-wise expense bar chart.

---

**Project Status: Completed**
