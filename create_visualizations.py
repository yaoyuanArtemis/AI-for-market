#!/usr/bin/env python3
"""
Visualization Script for Financial Analysis
Generates charts for executive summary
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

# Set professional style
plt.style.use('seaborn-v0_8-whitegrid')
sns.set_palette("husl")

# Load data
print("Loading data...")
prices = pd.read_csv('price_data.csv', index_col=0, parse_dates=True)
returns = pd.read_csv('returns_data.csv', index_col=0, parse_dates=True)
metrics = pd.read_csv('risk_return_metrics.csv', index_col=0)

# Market name mapping
market_names = {
    'AEX.AS': 'Netherlands AEX',
    'AS51.GI': 'Australia ASX',
    'SENSEX.BO': 'India SENSEX',
    'FCHI.GI': 'France CAC',
    '930050.CSI': 'China SSE',
    'GDAXI.GI': 'Germany DAX',
    'DJI.GI': 'US Dow Jones',
    'FTSE.GI': 'UK FTSE',
    'HSI.HI': 'Hong Kong HSI',
    'IBEX.GI': 'Spain IBEX',
    'N225.GI': 'Japan Nikkei',
    'NDX.GI': 'US NASDAQ',
    'SPX.GI': 'US S&P500',
    'SSMI.SIX': 'Swiss SMI',
    'STI.GI': 'Singapore STI',
    'GC.CMX': 'Gold',
    'B.IPE': 'Oil (Brent)'
}

print("Creating visualizations...")

# Figure 1: Risk-Return Scatter Plot
print("1. Creating risk-return scatter plot...")
fig, ax = plt.subplots(figsize=(12, 8))

top_markets = metrics.nlargest(10, 'Sharpe Ratio')
colors = plt.cm.RdYlGn(np.linspace(0.3, 0.9, len(top_markets)))

for i, (market, row) in enumerate(top_markets.iterrows()):
    ax.scatter(row['Ann. Volatility (%)'], row['Ann. Return (%)'],
              s=300, alpha=0.6, c=[colors[i]], edgecolors='black', linewidth=1.5)
    name = market_names.get(market, market).split()[0]
    ax.annotate(name,
                (row['Ann. Volatility (%)'], row['Ann. Return (%)']),
                xytext=(5, 5), textcoords='offset points',
                fontsize=9, fontweight='bold')

ax.set_xlabel('Annualized Volatility (%)', fontsize=12, fontweight='bold')
ax.set_ylabel('Annualized Return (%)', fontsize=12, fontweight='bold')
ax.set_title('Risk-Return Profile of Top 10 Markets (2019-2025)',
            fontsize=14, fontweight='bold', pad=20)
ax.grid(True, alpha=0.3)
ax.axhline(y=0, color='red', linestyle='--', linewidth=1, alpha=0.5)

plt.tight_layout()
plt.savefig('fig1_risk_return.png', dpi=300, bbox_inches='tight')
print("Saved: fig1_risk_return.png")
plt.close()

# Figure 2: Sharpe Ratio Rankings
print("2. Creating Sharpe ratio ranking chart...")
fig, ax = plt.subplots(figsize=(10, 6))

top10 = metrics.nlargest(10, 'Sharpe Ratio')
labels = [market_names.get(m, m).replace(' ', '\n') for m in top10.index]
colors_bar = plt.cm.RdYlGn(np.linspace(0.3, 0.9, len(top10)))

bars = ax.barh(range(len(top10)), top10['Sharpe Ratio'], color=colors_bar, edgecolor='black', linewidth=1)
ax.set_yticks(range(len(top10)))
ax.set_yticklabels(labels, fontsize=9)
ax.set_xlabel('Sharpe Ratio', fontsize=11, fontweight='bold')
ax.set_title('Top 10 Markets by Risk-Adjusted Returns (Sharpe Ratio)',
            fontsize=13, fontweight='bold', pad=15)
ax.invert_yaxis()
ax.grid(axis='x', alpha=0.3)

for i, (idx, value) in enumerate(top10['Sharpe Ratio'].items()):
    ax.text(value + 0.02, i, f'{value:.3f}', va='center', fontsize=9, fontweight='bold')

plt.tight_layout()
plt.savefig('fig2_sharpe_ranking.png', dpi=300, bbox_inches='tight')
print("Saved: fig2_sharpe_ranking.png")
plt.close()

# Figure 3: Correlation Heatmap
print("3. Creating correlation heatmap...")
main_markets = ['SPX.GI', 'NDX.GI', 'DJI.GI', 'GDAXI.GI', 'FTSE.GI',
                'N225.GI', 'HSI.HI', 'SENSEX.BO', 'GC.CMX', 'B.IPE']
corr_subset = returns[main_markets].corr()

rename_dict = {m: market_names.get(m, m).split()[0] + '\n' + market_names.get(m, m).split()[-1]
               if len(market_names.get(m, m).split()) > 1
               else market_names.get(m, m)
               for m in main_markets}
corr_subset = corr_subset.rename(index=rename_dict, columns=rename_dict)

fig, ax = plt.subplots(figsize=(11, 9))
sns.heatmap(corr_subset, annot=True, fmt='.2f', cmap='RdYlGn', center=0,
            square=True, linewidths=1, cbar_kws={"shrink": 0.8},
            vmin=-0.5, vmax=1.0, ax=ax)
ax.set_title('Market Correlation Matrix (2019-2025)',
            fontsize=13, fontweight='bold', pad=15)
plt.tight_layout()
plt.savefig('fig3_correlation.png', dpi=300, bbox_inches='tight')
print("Saved: fig3_correlation.png")
plt.close()

# Figure 4: Cumulative Returns
print("4. Creating cumulative returns chart...")
fig, ax = plt.subplots(figsize=(12, 6))

top5 = metrics.nlargest(5, 'Sharpe Ratio').index.tolist()
cumulative_returns = (1 + returns[top5]).cumprod()

for market in top5:
    name = market_names.get(market, market)
    ax.plot(cumulative_returns.index, cumulative_returns[market],
           linewidth=2.5, label=name, alpha=0.8)

ax.set_xlabel('Date', fontsize=11, fontweight='bold')
ax.set_ylabel('Cumulative Return (1 = Initial Investment)', fontsize=11, fontweight='bold')
ax.set_title('Cumulative Returns: Top 5 Markets by Sharpe Ratio (2019-2025)',
            fontsize=13, fontweight='bold', pad=15)
ax.legend(loc='upper left', fontsize=9, framealpha=0.9)
ax.grid(True, alpha=0.3)
ax.axhline(y=1, color='black', linestyle='--', linewidth=1, alpha=0.5)

plt.tight_layout()
plt.savefig('fig4_cumulative_returns.png', dpi=300, bbox_inches='tight')
print("Saved: fig4_cumulative_returns.png")
plt.close()

# Figure 5: Rolling Volatility
print("5. Creating rolling volatility chart...")
fig, ax = plt.subplots(figsize=(12, 6))

rolling_vol = returns[['SPX.GI', 'GC.CMX', 'HSI.HI']].rolling(window=60).std() * np.sqrt(252) * 100

for col in rolling_vol.columns:
    name = market_names.get(col, col)
    ax.plot(rolling_vol.index, rolling_vol[col], linewidth=2, label=name, alpha=0.8)

ax.set_xlabel('Date', fontsize=11, fontweight='bold')
ax.set_ylabel('60-Day Rolling Volatility (%)', fontsize=11, fontweight='bold')
ax.set_title('Rolling Volatility: Volatility Clustering Effect (2019-2025)',
            fontsize=13, fontweight='bold', pad=15)
ax.legend(loc='upper right', fontsize=10, framealpha=0.9)
ax.grid(True, alpha=0.3)

ax.axvline(pd.Timestamp('2024-01-01'), color='red', linestyle='--',
          linewidth=2, alpha=0.7, label='2024 Start')

plt.tight_layout()
plt.savefig('fig5_rolling_volatility.png', dpi=300, bbox_inches='tight')
print("Saved: fig5_rolling_volatility.png")
plt.close()

# Figure 6: Comprehensive Dashboard
print("6. Creating comprehensive dashboard...")
fig = plt.figure(figsize=(14, 10))
gs = fig.add_gridspec(2, 2, hspace=0.3, wspace=0.3)

# Subplot 1: Risk-Return
ax1 = fig.add_subplot(gs[0, 0])
top8 = metrics.nlargest(8, 'Sharpe Ratio')
colors_dash = plt.cm.RdYlGn(np.linspace(0.3, 0.9, len(top8)))
for i, (market, row) in enumerate(top8.iterrows()):
    ax1.scatter(row['Ann. Volatility (%)'], row['Ann. Return (%)'],
               s=200, alpha=0.7, c=[colors_dash[i]], edgecolors='black')
    name = market_names.get(market, market).split()[0]
    ax1.annotate(name, (row['Ann. Volatility (%)'], row['Ann. Return (%)']),
                fontsize=7, xytext=(3, 3), textcoords='offset points')
ax1.set_xlabel('Volatility (%)', fontsize=9, fontweight='bold')
ax1.set_ylabel('Return (%)', fontsize=9, fontweight='bold')
ax1.set_title('A. Risk-Return Profile', fontsize=10, fontweight='bold')
ax1.grid(True, alpha=0.3)

# Subplot 2: VaR Comparison
ax2 = fig.add_subplot(gs[0, 1])
var_data = metrics.nlargest(8, 'Sharpe Ratio')[['VaR 95% (%)', 'VaR 99% (%)']].abs()
var_data.index = [market_names.get(m, m).split()[0] for m in var_data.index]
var_data.plot(kind='bar', ax=ax2, color=['#ff9999', '#ff3333'], edgecolor='black', width=0.8)
ax2.set_ylabel('Value at Risk (%)', fontsize=9, fontweight='bold')
ax2.set_title('B. Downside Risk (VaR)', fontsize=10, fontweight='bold')
ax2.set_xlabel('')
ax2.legend(['95% VaR', '99% VaR'], fontsize=7)
ax2.grid(axis='y', alpha=0.3)
plt.setp(ax2.xaxis.get_majorticklabels(), rotation=45, ha='right', fontsize=7)

# Subplot 3: Maximum Drawdown
ax3 = fig.add_subplot(gs[1, 0])
dd_data = metrics.nlargest(8, 'Sharpe Ratio')['Max Drawdown (%)'].abs()
dd_data.index = [market_names.get(m, m).split()[0] for m in dd_data.index]
bars = ax3.barh(range(len(dd_data)), dd_data, color=plt.cm.Reds(dd_data/dd_data.max()), edgecolor='black')
ax3.set_yticks(range(len(dd_data)))
ax3.set_yticklabels(dd_data.index, fontsize=8)
ax3.set_xlabel('Maximum Drawdown (%)', fontsize=9, fontweight='bold')
ax3.set_title('C. Maximum Drawdown', fontsize=10, fontweight='bold')
ax3.invert_yaxis()
ax3.grid(axis='x', alpha=0.3)

# Subplot 4: Volatility Change
ax4 = fig.add_subplot(gs[1, 1])
vol_comp = pd.read_csv('volatility_comparison.csv', index_col=0)
vol_top = vol_comp.head(8)
vol_top.index = [market_names.get(m, m).split()[0] for m in vol_top.index]
x = np.arange(len(vol_top))
width = 0.35
ax4.bar(x - width/2, vol_top['Period 2019-2023'], width, label='2019-2023',
       color='skyblue', edgecolor='black')
ax4.bar(x + width/2, vol_top['Period 2024-2025'], width, label='2024-2025',
       color='lightcoral', edgecolor='black')
ax4.set_ylabel('Volatility (%)', fontsize=9, fontweight='bold')
ax4.set_title('D. Volatility: 2019-23 vs 2024-25', fontsize=10, fontweight='bold')
ax4.set_xticks(x)
ax4.set_xticklabels(vol_top.index, fontsize=7, rotation=45, ha='right')
ax4.legend(fontsize=7)
ax4.grid(axis='y', alpha=0.3)

fig.suptitle('Market Analysis Dashboard (2019-2025)', fontsize=14, fontweight='bold', y=0.995)
plt.savefig('fig6_dashboard.png', dpi=300, bbox_inches='tight')
print("Saved: fig6_dashboard.png")
plt.close()

print("\n" + "="*80)
print("All visualizations completed!")
print("="*80)
print("\nGenerated charts:")
print("  1. fig1_risk_return.png - Risk-return scatter plot")
print("  2. fig2_sharpe_ranking.png - Sharpe ratio rankings")
print("  3. fig3_correlation.png - Correlation heatmap")
print("  4. fig4_cumulative_returns.png - Cumulative returns")
print("  5. fig5_rolling_volatility.png - Rolling volatility")
print("  6. fig6_dashboard.png - Comprehensive dashboard")
