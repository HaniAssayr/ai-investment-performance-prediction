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

The project covers:

Ticker      Asset
AAPL      Apple Inc. 
MSFT      Microsoft Corporation 
GOOGL     Alphabet Inc. 
AMZN      Amazon.com Inc. 
NVDA      NVIDIA Corporation 
SPY       S&P 500 ETF benchmark 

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
