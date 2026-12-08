"""Streamlit dashboard for S&P 500 Risk vs. Return, Moving Averages, and Correlations."""

import pickle

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
import streamlit as st

st.set_page_config(page_title="Stock Market Risk & Return", layout="wide")


@st.cache_data
def load_cleaned_stocks() -> pd.DataFrame:
    df = pd.read_csv("cleaned_stocks.csv")
    df["date"] = pd.to_datetime(df["date"])
    return df


@st.cache_resource
def load_summary_bundle() -> dict:
    with open("stock_risk_summary.pkl", "rb") as f:
        return pickle.load(f)


df = load_cleaned_stocks()
bundle = load_summary_bundle()
all_tickers = sorted(df["Name"].unique())
default_list = [t for t in bundle["tech_tickers"] if t in all_tickers]

with st.sidebar:
    st.title("Stock Market Risk")
    st.write(
        "Compare daily returns, annualized volatility, moving averages, correlations, "
        "and Sharpe ratios across S&P 500 stocks."
    )
    selected_tickers = st.multiselect("Select Stocks to Compare", options=all_tickers, default=default_list)
    risk_free = st.slider("Risk-Free Rate (%)", min_value=0.0, max_value=6.0, value=2.0, step=0.5) / 100.0
    focus_ticker = st.selectbox("Stock for Moving Average Chart", options=selected_tickers or default_list)

st.title("S&P 500 Stock Risk, Return & Sharpe Ratio Analysis")

if not selected_tickers:
    st.info("Select at least one stock ticker in the sidebar.")
    st.stop()

subset = df[df["Name"].isin(selected_tickers)]
prices = subset.pivot(index="date", columns="Name", values="close").sort_index().dropna(how="all")
returns = prices.pct_change().dropna(how="all")

rows = []
for ticker in prices.columns:
    r = returns[ticker].dropna()
    ann_ret = float(r.mean() * 252)
    ann_vol = float(r.std() * np.sqrt(252))
    sharpe = (ann_ret - risk_free) / ann_vol if ann_vol > 1e-8 else 0.0
    cum_ret = float((prices[ticker].dropna().iloc[-1] / prices[ticker].dropna().iloc[0]) - 1.0)
    rows.append(
        {
            "Ticker": ticker,
            "Annualized Return (%)": round(ann_ret * 100.0, 2),
            "Annualized Risk / Volatility (%)": round(ann_vol * 100.0, 2),
            "Sharpe Ratio": round(sharpe, 3),
            "5Y Cumulative Return (%)": round(cum_ret * 100.0, 2),
        }
    )
summary_df = pd.DataFrame(rows).sort_values("Sharpe Ratio", ascending=False).reset_index(drop=True)

top_row = summary_df.iloc[0]
c1, c2, c3 = st.columns(3)
c1.metric("Best Risk-Adjusted Stock (Sharpe)", top_row["Ticker"], f"Sharpe {top_row['Sharpe Ratio']}")
c2.metric("Highest Annualized Return", summary_df.sort_values("Annualized Return (%)", ascending=False).iloc[0]["Ticker"])
c3.metric("Lowest Volatility", summary_df.sort_values("Annualized Risk / Volatility (%)", ascending=True).iloc[0]["Ticker"])

st.subheader("Risk vs. Return Summary Table")
st.dataframe(summary_df, use_container_width=True, hide_index=True)

col_left, col_right = st.columns(2)
with col_left:
    st.subheader("Risk vs. Return Scatter")
    fig1, ax1 = plt.subplots(figsize=(6.5, 4.5))
    ax1.scatter(summary_df["Annualized Risk / Volatility (%)"], summary_df["Annualized Return (%)"], s=110, alpha=0.85)
    for _, row in summary_df.iterrows():
        ax1.annotate(
            row["Ticker"],
            (row["Annualized Risk / Volatility (%)"], row["Annualized Return (%)"]),
            xytext=(5, 4),
            textcoords="offset points",
        )
    ax1.set_xlabel("Annualized Risk / Volatility (%)")
    ax1.set_ylabel("Annualized Return (%)")
    ax1.set_title("Return vs. Risk (Higher & Further Left = Better Sharpe)")
    ax1.grid(alpha=0.3)
    st.pyplot(fig1)
    plt.close(fig1)

with col_right:
    st.subheader("Daily Return Correlation Matrix")
    fig2, ax2 = plt.subplots(figsize=(6.5, 4.5))
    sns.heatmap(returns.corr(), annot=True, fmt=".2f", cmap="coolwarm", ax=ax2)
    ax2.set_title("Correlation of Daily Returns")
    st.pyplot(fig2)
    plt.close(fig2)

st.divider()
st.subheader(f"{focus_ticker} Close Price & Moving Averages (20 / 50 / 200 Day)")
ma_df = df[df["Name"] == focus_ticker].set_index("date")[["close", "MA_20", "MA_50", "MA_200"]]
st.line_chart(ma_df)
