import pandas as pd
import numpy as np

# Historical stock prices
prices = pd.Series([100, 105, 102, 110, 99])

# Calculate simple returns
simple_returns = prices.pct_change()

# Calculate log returns
log_returns = np.log(prices / prices.shift(1))

print("Stock Prices:")
print(prices)

print("\nSimple Returns:")
print(simple_returns)

print("\nLog Returns:")
print(log_returns)