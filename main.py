import pandas as pd
import matplotlib.pyplot as plt


df= pd.read_csv("data/stock_data.csv", header=[0,1], index_col=0)

# remove the extra header row:
df= df.iloc[1:].copy()

# covert index to dates:
df.index= pd.to_datetime(df.index)
df.index.name= 'Date'

# converting values to numeric:
df= df.apply(pd.to_numeric, errors='coerce')

# print(df.shape)
# print(df.head(5))
# print(df.isna().sum().sum())
# print(df.iloc[:,0].min(), 'to', df.iloc[:,0].max())

# 1. Yesterday's return (lagged return)
features = daily_returns.shift(1).add_suffix('_lag1')

# 2. Average return over the past 5 days
features['AAPL_ma5'] = daily_returns['AAPL'].rolling(5).mean()

