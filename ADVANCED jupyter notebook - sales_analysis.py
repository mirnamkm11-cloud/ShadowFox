# Sales Data Analysis Project

# Import libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# -------------------------------
# Creating sample dataset
# -------------------------------
np.random.seed(10)

dates = pd.date_range(start='2024-01-01', periods=50, freq='D')

df = pd.DataFrame({
    'Date': dates,
    'Gross Sales': np.random.randint(1000, 5000, 50),
    'COGS': np.random.randint(500, 2500, 50),
    'Manufacturing Cost': np.random.randint(200, 1200, 50),
    'Freight Cost': np.random.randint(50, 400, 50)
})

# Creating new columns
df['Net Sales'] = df['Gross Sales'] - np.random.randint(100, 500, 50)
df['Profit'] = df['Net Sales'] - (df['COGS'] + df['Manufacturing Cost'] + df['Freight Cost'])

# -------------------------------
# Viewing dataset
# -------------------------------
print("First 5 rows:\n", df.head())

print("\nDataset shape:", df.shape)

print("\nColumns:", df.columns)

print("\nSummary:\n", df.describe())

# -------------------------------
# Checking missing values
# -------------------------------
print("\nMissing values:\n", df.isnull().sum())

# -------------------------------
# Creating Profit Margin
# -------------------------------
df['Profit Margin'] = (df['Profit'] / df['Net Sales']) * 100

# -------------------------------
# Research Question
# How do costs affect profit?
# -------------------------------

# -------------------------------
# Plot 1: Net Sales Distribution
# -------------------------------
plt.figure()
plt.hist(df['Net Sales'], bins=10)
plt.title("Net Sales Distribution")
plt.xlabel("Net Sales")
plt.ylabel("Count")
plt.show()

# -------------------------------
# Plot 2: Profit Distribution
# -------------------------------
plt.figure()
plt.hist(df['Profit'], bins=10)
plt.title("Profit Distribution")
plt.xlabel("Profit")
plt.ylabel("Count")
plt.show()

# -------------------------------
# Plot 3: Manufacturing Cost vs Profit
# -------------------------------
plt.figure()
plt.scatter(df['Manufacturing Cost'], df['Profit'])
plt.title("Manufacturing Cost vs Profit")
plt.xlabel("Manufacturing Cost")
plt.ylabel("Profit")
plt.show()

# -------------------------------
# Plot 4: Freight Cost vs Profit
# -------------------------------
plt.figure()
plt.scatter(df['Freight Cost'], df['Profit'])
plt.title("Freight Cost vs Profit")
plt.xlabel("Freight Cost")
plt.ylabel("Profit")
plt.show()

# -------------------------------
# Plot 5: Cost Comparison
# -------------------------------
costs = df[['COGS', 'Manufacturing Cost', 'Freight Cost']].sum()

plt.figure()
costs.plot(kind='bar')
plt.title("Total Cost Comparison")
plt.ylabel("Amount")
plt.show()

# -------------------------------
# Monthly Net Sales
# -------------------------------
df['Date'] = pd.to_datetime(df['Date'])
monthly_sales = df.groupby(df['Date'].dt.month)['Net Sales'].sum()

plt.figure()
monthly_sales.plot(marker='o')
plt.title("Monthly Net Sales")
plt.xlabel("Month")
plt.ylabel("Net Sales")
plt.show()

# -------------------------------
# Conclusion (printed)
# -------------------------------
print("\nConclusion:")
print("Profit depends on sales and costs.")
print("Higher costs reduce profit.")
print("Graphs help understand the relationship easily.")