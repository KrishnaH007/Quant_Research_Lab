# Quantitative Research & Financial Modeling

A collection of quantitative finance projects exploring financial risk measurement, stochastic modeling, equity factor attribution, machine learning, algorithmic backtesting, and market microstructure.

The repository combines financial mathematics, statistical analysis, Python programming, and machine learning to investigate financial markets through practical implementations.

## Project Modules

### 1. Stock Risk Analysis
Historical stock analysis and portfolio risk measurement using Apple (AAPL) market data.

**Key concepts:**
- Daily and logarithmic returns
- Historical and parametric Value at Risk (VaR)
- Monte Carlo VaR
- Expected Shortfall
- Rolling volatility
- Moving averages
- Risk vs. expected return
- Monte Carlo stock price projections

**Libraries:** NumPy, Pandas, Matplotlib, SciPy, yfinance

### 2. Geometric Brownian Motion
Implementation of a stochastic process to simulate possible future stock price trajectories.

**Key concepts:**
- Historical drift and volatility estimation
- Geometric Brownian Motion
- Monte Carlo simulation
- Expected future stock price
- 90% prediction intervals

**Libraries:** NumPy, Pandas, Matplotlib, yfinance

### 3. Equity Factor Attribution
Regression-based analysis of stock returns against broader market movements.

**Key concepts:**
- CAPM-style regression
- Market beta estimation
- Alpha estimation
- R-squared analysis
- Systematic and residual risk decomposition

**Libraries:** NumPy, Pandas, Matplotlib, Statsmodels, yfinance

### 4. XGBoost – Directional Classification
Machine learning implementation for classifying future stock price direction using technical indicators.

**Key concepts:**
- RSI and momentum
- Moving average trend distance
- Rolling volatility
- Volume shock
- XGBoost classification
- Model evaluation
- Feature importance
- BUY/HOLD/SELL signal generation

**Libraries:** XGBoost, Scikit-learn, NumPy, Pandas, Matplotlib, yfinance

### 5. Algorithmic Backtesting
Historical simulation of a moving-average crossover trading strategy using Backtrader.

**Key concepts:**
- Moving-average crossover strategy
- Order execution
- Brokerage commissions
- Slippage
- Sharpe ratio
- Maximum drawdown
- Trade analysis

**Libraries:** Backtrader, NumPy, Pandas, Matplotlib, yfinance

### 6. Hawkes Process – Market Microstructure
Implementation of a self-exciting point process to model clustered event arrivals.

**Key concepts:**
- Exponential Hawkes Process
- Event intensity estimation
- Ogata's Thinning Algorithm
- Event clustering
- Maximum Likelihood Estimation

**Libraries:** NumPy, Pandas, Matplotlib, SciPy

## Technology Stack

- **Language:** Python
- **Data Analysis:** NumPy, Pandas
- **Visualization:** Matplotlib
- **Financial Data:** Yahoo Finance (yfinance)
- **Statistical Modeling:** SciPy, Statsmodels
- **Machine Learning:** XGBoost, Scikit-learn
- **Backtesting:** Backtrader
- **Environment:** Jupyter Notebook

## Project Structure

```text
quant-research-lab/
│
├── stock-risk-analysis/
├── geometric-brownian-motion/
├── equity-factor-attribution/
├── XGBoost/
├── backtesting/
├── Hawkes-engine/
│
├── data/
├── venv/
└── README.md
```

## Installation and Setup

Clone the repository:

```bash
git clone <your-github-repository-url>
cd quant-research-lab
```

Create a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install numpy pandas matplotlib scipy statsmodels scikit-learn yfinance jupyter xgboost backtrader
```

Launch Jupyter:

```bash
jupyter notebook
```

Open the relevant module notebook and execute the cells in sequence.

## Disclaimer

This repository is intended for educational and research purposes. Historical data, simulated outcomes, and model-generated signals should not be interpreted as investment recommendations or guarantees of future performance.