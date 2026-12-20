# AI Investment Performance Prediction

## Overview
This project explores whether historical stock market data can help 
predict short-term investment performance using machine learning.

The goal is to build and evaluate a predictive model that estimates 
whether a stock's return over the next five trading days will be positive.

## Business Problem
Investors face uncertainty when evaluating short-term market performance. 
This project investigates whether historical price patterns, returns, and 
volatility contain useful information for predicting future stock returns.

## Objectives
- Collect historical stock market data using Python.
- Explore historical returns, price movements, and volatility.
- Engineer features for machine learning.
- Train and evaluate predictive models using time-based validation.
- Compare model predictions against simple baseline strategies and a market benchmark.

## Dataset
Historical daily market data is collected from Yahoo Finance using the `yfinance` Python library.

| Ticker | Asset |
|---|---|
| AAPL | Apple Inc. |
| MSFT | Microsoft Corporation |
| GOOGL | Alphabet Inc. |
| AMZN | Amazon.com Inc. |
| NVDA | NVIDIA Corporation |
| SPY | S&P 500 ETF (benchmark) |
git 
The dataset includes daily price information and trading volume. 
Adjusted prices are used to account for stock splits and dividends.

## Methodology
1. Data collection and validation
2. Exploratory data analysis (EDA)
3. Feature engineering
4. Machine learning model development
5. Evaluation on unseen future periods
6. Comparison with baseline and benchmark performance

## Limitations
Financial markets are uncertain, and historical patterns may not persist.
Predictive performance does not guarantee profitable investment decisions. 
The project will use chronological train/test splits to reduce data leakage 
and will consider transaction costs when evaluating investment strategies.

## Disclaimer
This project is for educational and research purposes only. It does not constitute financial advice.

## Exploratory Data Analysis (EDA) Summary

The EDA examined historical growth, returns, volatility, correlations, maximum drawdown, risk-adjusted performance, and data quality across five stocks (AAPL, AMZN, GOOGL, MSFT, and NVDA), using SPY as the benchmark.

### Key Findings
- **Growth:** NVDA demonstrated the strongest historical growth, accompanied by the highest volatility.
- **Risk:** NVDA recorded the largest maximum drawdown (−66.34%), while SPY had the smallest (−33.72%).
- **Correlation:** All five stocks showed positive correlations with SPY. MSFT had the highest correlation (0.756).
- **Risk-adjusted performance:** NVDA achieved the highest Sharpe ratio (0.974), compared with 0.582 for SPY.
- **Data quality:** No missing values or duplicate dates were detected. Extreme returns were identified and require investigation but were not automatically removed.

### Conclusion
The analysis highlights a trade-off between growth and risk. NVDA delivered the strongest historical performance but also experienced substantial volatility and drawdowns, while SPY exhibited lower downside risk. These findings establish a foundation for feature engineering, time-series model development, and evaluation of ML-driven investment strategies against the benchmark.

*Note: All findings are historical and do not guarantee future performance.*