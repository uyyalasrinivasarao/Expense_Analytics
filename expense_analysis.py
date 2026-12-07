import pandas as pd
import matplotlib.pyplot as plt

# 1. Read original dataset
df = pd.read_csv('expenses.csv')

print("Original rows:", len(df))
print("Missing values:", df['amount'].isna().sum())

# 2. Check empty dataset
if df.empty:
    raise SystemExit("Error: Dataset is empty!")

# 3. Convert amount into numeric
df['amount'] = pd.to_numeric(df['amount'], errors='coerce')

# 4. Remove duplicate transaction IDs
df = df.drop_duplicates(subset='transaction_id', keep='first').copy()

# 5. Handle missing amounts
if df['amount'].isna().all():
    raise SystemExit("Error: All amounts are missing!")

median = df['amount'].median()
df['amount'] = df['amount'].fillna(median)

# 6. Save cleaned data
df.to_csv('clean.csv', index=False)

# 7. Calculate category totals
totals = df.groupby('category')['amount'].sum()
print("\nCategory totals:")
print(totals)

# 8. Create bar chart
totals.plot(kind='bar', title='Expenses by Category')
plt.xlabel('Category')
plt.ylabel('Total Amount (Rs.)')
plt.tight_layout()
plt.savefig('category_totals.png')

print("\nProject completed successfully!")