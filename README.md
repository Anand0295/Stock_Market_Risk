# Stock Market Risk Analysis

## About Dataset

The **S&P 500 Stock Data** dataset (`all_stocks_5yr.csv`) contains 5 years of historical daily opening, high, low, closing prices, and trading volume across S&P 500 companies (**619,040 rows**). It is widely used for financial time-series analysis, return-vs-volatility modeling, technical indicator computation, and portfolio correlation studies.

The dataset allows analysts to measure daily returns, moving averages, annualized volatility, return correlations, and risk-adjusted performance using the Sharpe ratio--showing why high returns cannot be judged without the risk behind them.

## Dataset Features

- **date:** Trading date.
- **open / high / low / close:** Daily stock prices in USD.
- **volume:** Number of shares traded.
- **Name:** Ticker symbol (e.g., `AAPL`, `MSFT`, `AMZN`, `GOOGL`, `FB`, `NVDA`).

## Potential Applications

- Financial Time-Series Analysis
- Daily Return & Cumulative Return Tracking
- Volatility & Sharpe Ratio Benchmarking
- Moving Average Crossover Analysis (`20`, `50`, `200` Day)
- Stock Correlation & Diversification Heatmaps
- Interactive Finance Dashboards with Streamlit

## Learning Objectives

- Compute daily percentage returns and annualized volatility (`std * sqrt(252)`).
- Calculate rolling `20-day`, `50-day`, and `200-day` moving averages.
- Compare big tech stocks using a Risk vs. Return scatter plot and Sharpe ratio.
- Measure co-movement across equities with daily return correlation matrices.

## Dataset Characteristics

- Number of Records: **619,040**
- Number of Features: **7**
- File Format: **CSV**
- Data Type: Financial Time-Series Data
- Domain: Quantitative Finance and Portfolio Risk

This dataset is ideal for learners exploring financial analytics as well as practitioners demonstrating quantitative risk-return comparison in Python.

## Live App

[Stock Market Risk (Streamlit)](https://stockmarketrisk-oqjcxqvegpytj2m9t9we6x.streamlit.app)
