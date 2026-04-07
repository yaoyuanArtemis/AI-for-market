#!/usr/bin/env python3
"""
Financial Data Analysis Script
ELEC7082 Project - Global Market Risk-Return Analysis
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

# Set display options
pd.set_option('display.max_columns', None)
pd.set_option('display.width', None)
pd.set_option('display.max_rows', 50)

# Set matplotlib
plt.rcParams['figure.figsize'] = (14, 8)
plt.style.use('seaborn-v0_8-darkgrid')

print("="*80)
print("ELEC7082 - AI in Finance Project Analysis")
print("Global Market Risk-Return Analysis")
print("="*80)

# 1. Load data
print("\n1. Loading data...")
df = pd.read_excel("Data2019-25_for_Project2026.xlsx", sheet_name='AllSeries', skiprows=4)
print(f"Data shape: {df.shape}")
print(f"\nFirst rows:\n{df.head()}")
print(f"\nColumn names: {df.columns.tolist()}")

# Set first column as Date
df.columns = ['Date'] + list(df.columns[1:])
print(f"\nCorrected column names: {df.columns.tolist()}")

# Convert date column
df['Date'] = pd.to_datetime(df['Date'])
df = df.dropna(subset=['Date'])

print(f"\nCleaned data shape: {df.shape}")
print(f"Date range: {df['Date'].min()} to {df['Date'].max()}")
print(f"Number of observations: {len(df)}")

# 2. Data preprocessing
print("\n" + "="*80)
print("2. Data preprocessing...")
print("="*80)

# Set date as index
df.set_index('Date', inplace=True)
df.sort_index(inplace=True)

# View all columns (markets)
markets = df.columns.tolist()
print(f"\nAll markets/assets ({len(markets)} total):")
for i, market in enumerate(markets, 1):
    print(f"  {i}. {market}")

# Check missing values
print(f"\nMissing values:")
missing = df.isnull().sum()
print(missing[missing > 0])

# Fill missing values (forward fill)
df_filled = df.fillna(method='ffill')

# 3. Calculate log returns
print("\n" + "="*80)
print("3. Calculating log returns...")
print("="*80)

returns = np.log(df_filled / df_filled.shift(1))
returns = returns.dropna()

print(f"Returns data shape: {returns.shape}")
print(f"\nReturns descriptive statistics:")
print(returns.describe())

# Save intermediate results
df_filled.to_csv('price_data.csv')
returns.to_csv('returns_data.csv')
print("\nPrice data saved to price_data.csv")
print("Returns data saved to returns_data.csv")

# 4. Calculate key metrics
print("\n" + "="*80)
print("4. Calculating risk and return metrics...")
print("="*80)

# Annualization factor (assume 252 trading days per year)
trading_days = 252

# Calculate key metrics for each market
results = pd.DataFrame(index=markets)

# Total return
results['Total Return (%)'] = ((df_filled.iloc[-1] / df_filled.iloc[0] - 1) * 100)

# Annualized return
n_years = len(df_filled) / trading_days
results['Ann. Return (%)'] = (((df_filled.iloc[-1] / df_filled.iloc[0]) ** (1/n_years) - 1) * 100)

# Annualized volatility
results['Ann. Volatility (%)'] = (returns.std() * np.sqrt(trading_days) * 100)

# Sharpe ratio (assume risk-free rate = 0)
results['Sharpe Ratio'] = results['Ann. Return (%)'] / results['Ann. Volatility (%)']

# Maximum drawdown
def calculate_max_drawdown(prices):
    cummax = prices.cummax()
    drawdown = (prices - cummax) / cummax
    return drawdown.min() * 100

results['Max Drawdown (%)'] = df_filled.apply(calculate_max_drawdown)

# VaR (95% and 99%)
results['VaR 95% (%)'] = returns.quantile(0.05) * 100
results['VaR 99% (%)'] = returns.quantile(0.01) * 100

# Expected Shortfall / CVaR (95% and 99%)
results['CVaR 95% (%)'] = returns[returns <= returns.quantile(0.05)].mean() * 100
results['CVaR 99% (%)'] = returns[returns <= returns.quantile(0.01)].mean() * 100

# Skewness and kurtosis
results['Skewness'] = returns.skew()
results['Kurtosis'] = returns.kurtosis()

# Sort and display
results_sorted = results.sort_values('Sharpe Ratio', ascending=False)
print("\nKey metrics summary (sorted by Sharpe ratio):")
print(results_sorted.round(3))

# Save results
results_sorted.to_csv('risk_return_metrics.csv')
print("\nRisk-return metrics saved to risk_return_metrics.csv")

# 5. Period comparison
print("\n" + "="*80)
print("5. Period comparison analysis (2019-2023 vs 2024-2025)...")
print("="*80)

# Split time periods
split_date = '2024-01-01'
period1 = returns[returns.index < split_date]
period2 = returns[returns.index >= split_date]

print(f"Period 1 (2019-2023): {len(period1)} observations")
print(f"Period 2 (2024-2025): {len(period2)} observations")

# Compare volatility
vol_comparison = pd.DataFrame({
    'Period 2019-2023': period1.std() * np.sqrt(trading_days) * 100,
    'Period 2024-2025': period2.std() * np.sqrt(trading_days) * 100
})
vol_comparison['Change (%)'] = ((vol_comparison['Period 2024-2025'] / vol_comparison['Period 2019-2023'] - 1) * 100)
vol_comparison = vol_comparison.sort_values('Change (%)', ascending=False)

print("\nVolatility change:")
print(vol_comparison.round(2))

vol_comparison.to_csv('volatility_comparison.csv')
print("\nVolatility comparison saved to volatility_comparison.csv")

# 6. Correlation analysis
print("\n" + "="*80)
print("6. Market correlation analysis...")
print("="*80)

correlation_matrix = returns.corr()
print("\nCorrelation coefficient matrix:")
print(correlation_matrix.round(3))

correlation_matrix.to_csv('correlation_matrix.csv')
print("\nCorrelation matrix saved to correlation_matrix.csv")

# Find high and low correlation pairs
high_corr = []
low_corr = []
for i in range(len(correlation_matrix.columns)):
    for j in range(i+1, len(correlation_matrix.columns)):
        corr_val = correlation_matrix.iloc[i, j]
        pair = (correlation_matrix.columns[i], correlation_matrix.columns[j], corr_val)
        if corr_val > 0.7:
            high_corr.append(pair)
        elif corr_val < 0.2:
            low_corr.append(pair)

print(f"\nHighly correlated market pairs (r > 0.7): {len(high_corr)} pairs")
for pair in sorted(high_corr, key=lambda x: x[2], reverse=True)[:10]:
    print(f"  {pair[0]} - {pair[1]}: {pair[2]:.3f}")

print(f"\nLow correlation market pairs (r < 0.2): {len(low_corr)} pairs")
for pair in sorted(low_corr, key=lambda x: x[2])[:10]:
    print(f"  {pair[0]} - {pair[1]}: {pair[2]:.3f}")

print("\n" + "="*80)
print("Analysis complete!")
print("="*80)
