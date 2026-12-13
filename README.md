# Portfolio Optimization & Quantitative Risk Management

**An End-to-End Quantitative Finance Project | Python · Portfolio Theory · Optimization · Risk Management · Streamlit**

Building a quantitative portfolio analysis and optimization framework to evaluate asset allocation strategies, measure financial risk and assess portfolio performance under different market conditions.

## Project Overview

Portfolio construction involves balancing expected returns against risk while accounting for the relationships between financial assets.

The objective of this project is to develop a quantitative framework that applies Modern Portfolio Theory to the construction, optimization and evaluation of diversified investment portfolios.

The project follows an end-to-end quantitative finance workflow: from collecting historical market data and analysing asset returns to implementing portfolio optimization algorithms, measuring potential losses and evaluating strategies through out-of-sample backtesting.

The final step consists of building an interactive Streamlit dashboard to explore portfolio allocations, compare optimization strategies and visualize their risk-return characteristics.

**The central question:**

How can quantitative methods be used to construct, optimize and evaluate diversified portfolios while accounting for risk, estimation uncertainty and changing market conditions?

## Key Features

- Historical market data collection and financial data analysis.
- Statistical analysis of asset returns and correlations.
- Portfolio evaluation based on Modern Portfolio Theory.
- Four portfolio allocation strategies.
- Efficient frontier construction.
- Historical and parametric Value at Risk (VaR).
- Conditional Value at Risk (CVaR).
- Out-of-sample portfolio evaluation.
- Rolling-window backtesting with transaction costs.
- Interactive portfolio optimization dashboard.

## Analytical Approach

The project was structured into eight complementary phases.

### 1. Financial Data Collection

The initial stage focused on collecting and preparing historical market data.

Seven ETFs were selected to represent different asset classes and geographical exposures:

| Ticker | Asset Exposure |
|---|---|
| SPY | US Large-Cap Equities |
| VEA | Developed Markets ex-US |
| VWO | Emerging Markets |
| AGG | US Aggregate Bonds |
| IEF | US Treasury Bonds (7–10 Years) |
| TLT | US Treasury Bonds (20+ Years) |
| GLD | Gold |

Historical adjusted closing prices were retrieved using `yfinance`.

**Dataset characteristics:**
- Historical period: January 2015 – December 2025.
- 2,766 daily price observations per asset.
- 7 financial assets.
- No missing values or duplicate dates in the final price dataset.

The objective was to establish a consistent dataset suitable for subsequent statistical analysis and portfolio construction.

### 2. Returns & Statistical Analysis

The second stage focused on understanding the statistical behaviour of each asset.

Both simple and logarithmic returns were calculated.

Key analyses included:

- Daily and annualized returns.
- Variance and standard deviation.
- Skewness and kurtosis.
- Return distributions.
- Correlation matrix.
- Comparison of asset risk and performance.

This stage helped identify differences in return behaviour, volatility and diversification potential across the selected ETFs.

### 3. Exploratory Data Analysis & Risk Analysis

A deeper analysis was conducted to investigate historical asset performance and downside risk.

The analysis included:

- Normalized price evolution.
- Cumulative returns.
- Individual drawdowns.
- Maximum Drawdown calculations.
- Rolling volatility.
- Correlation analysis across different market periods.
- Volatility comparisons during different market conditions.

One important observation was that correlations between assets are not constant over time. During periods of market stress, diversification benefits may become less reliable.

The analysis also highlighted the sensitivity of long-duration Treasury bonds to changes in interest rates.

### 4. Modern Portfolio Theory & Portfolio Mathematics

This phase introduced the mathematical foundations of portfolio construction based on Harry Markowitz's Modern Portfolio Theory.

Portfolio expected return was calculated as:

$$
E(R_p) = w^T \mu
$$

Portfolio variance was calculated using the covariance matrix:

$$
\sigma_p^2 = w^T \Sigma w
$$

Where:

- \(w\) represents the vector of portfolio weights.
- \(\mu\) represents the vector of expected asset returns.
- \(\Sigma\) represents the covariance matrix of asset returns.

Python functions were implemented to calculate portfolio return, variance and volatility.

The analysis also demonstrated how correlations between assets influence total portfolio risk and how diversification can reduce volatility.

### 5. Portfolio Optimization & Efficient Frontier

An optimization engine was developed using `scipy.optimize.minimize`.

Four allocation strategies were implemented:

**Equal Weight Portfolio**

Allocates the same proportion of capital to every selected asset.

**Minimum Variance Portfolio**

Finds the allocation that minimizes portfolio variance.

**Maximum Sharpe Portfolio**

Maximizes the Sharpe Ratio, using a risk-free rate assumption of 2%.

**Target Return Portfolio**

Minimizes portfolio variance while satisfying a specified annual return target.

The optimization framework supports constraints such as:

- Portfolio weights summing to 100%.
- Long-only positions.
- Maximum allocation per asset.
- Target annual return.

An efficient frontier was constructed by solving the minimum-variance optimization problem across different target return levels.

Additional experiments investigated:

- The impact of maximum allocation constraints.
- Short-selling and negative portfolio weights.
- The relationship between concentration and portfolio risk.
- Sensitivity to changes in expected return assumptions.

### 6. Quantitative Risk Management: VaR & CVaR

This phase focused on estimating potential portfolio losses using different risk measurement techniques.

Three methods were implemented:

**Historical VaR**

Estimates potential losses directly from observed historical returns, without assuming a specific probability distribution.

**Parametric VaR**

Estimates potential losses under a normal distribution assumption, using the portfolio mean and standard deviation.

**Historical CVaR**

Measures the average loss beyond the historical VaR threshold, providing additional information about tail risk.

Both 95% and 99% confidence levels were considered.

The risk analysis also included:

- Comparison of four portfolio strategies.
- Worst daily portfolio returns.
- Historical stress-period analysis.
- Sensitivity to different historical estimation windows.
- Comparison between VaR and CVaR.

The results highlighted differences in downside risk across optimization strategies and demonstrated how risk estimates depend on the historical data used.

### 7. Backtesting & Out-of-Sample Evaluation

The objective of this phase was to evaluate whether optimized portfolios maintained their performance on data that had not been used to construct them.

A chronological train-test split was implemented:

| Period | Purpose |
|---|---|
| 2015–2020 | Training and portfolio estimation |
| 2021–2025 | Out-of-sample evaluation |

Two approaches were compared.

**Static Portfolio Evaluation**

Portfolio weights were estimated using the training period and then applied to the out-of-sample period without rebalancing.

**Rolling Window Backtesting**

Portfolio allocations were periodically re-estimated using historical data only.

The rolling backtest used:

- 756 trading days for the estimation window (approximately 3 years).
- 63 trading days between rebalancing dates (approximately one quarter).
- 0.1% transaction cost assumption.

The strategies were evaluated using several performance and risk indicators:

- Annualized Return.
- Compound Annual Growth Rate (CAGR).
- Annualized Volatility.
- Sharpe Ratio.
- Sortino Ratio.
- Maximum Drawdown.
- Calmar Ratio.
- Turnover.
- VaR and CVaR.

The comparison showed that the performance of optimized portfolios can change considerably between in-sample and out-of-sample periods.

It also highlighted the importance of allocation stability, transaction costs and estimation uncertainty.

### 8. Interactive Streamlit Dashboard

The final phase transformed the quantitative analysis into an interactive application.

The dashboard provides a single-page interface to explore portfolio construction, optimization and risk metrics.

Its main features include:

- **Portfolio Configuration:** select assets, optimization method and allocation constraints.
- **Asset Allocation:** visualize recommended portfolio weights.
- **Performance & Risk:** inspect expected annual return, volatility, Sharpe Ratio, Sortino Ratio, Maximum Drawdown and VaR/CVaR.
- **Efficient Frontier:** visualize the relationship between portfolio risk and expected return.
- **Strategy Comparison:** compare Equal Weight, Minimum Variance, Maximum Sharpe and Target Return portfolios.
- **Historical Performance:** visualize the evolution of portfolio values over time.

The objective is to make portfolio optimization and risk analysis accessible through an interactive financial analytics interface.

## Dashboard Preview

The following screenshots illustrate the Streamlit application.

**Portfolio Overview**

![Dashboard Overview](screenshots/dashboard_overview.png)

**Portfolio Allocation**

![Portfolio Allocation](screenshots/portfolio_allocation.png)

**Risk Metrics**

![Risk Metrics](screenshots/metrics.png)

**Efficient Frontier & Strategy Comparison**

![Efficient Frontier](screenshots/efficient_frontier.png)

*Replace these image paths with your actual screenshots.*

## Technology Stack

| Area | Technologies |
|---|---|
| Programming | Python |
| Data Manipulation | Pandas, NumPy |
| Financial Data | yfinance |
| Statistical Analysis | NumPy, SciPy |
| Portfolio Optimization | SciPy |
| Data Visualization | Matplotlib, Seaborn |
| Interactive Dashboard | Streamlit |
| Development Environment | Jupyter Notebook |
| Version Control | Git, GitHub |

## Project Structure

```text
portfolio-optimization-risk-management/
│
├── app.py
├── adj_close.csv
├── requirements.txt
├── .gitignore
│
├── 01_data_collection.ipynb
├── 02_returns_and_statistics.ipynb
├── 03_exploratory_risk_analysis.ipynb
├── 04_portfolio_mathematics.ipynb
├── 05_portfolio_optimization.ipynb
├── 06_risk_management.ipynb
├── 07_portfolio_backtesting.ipynb
│
└── screenshots/
    ├── dashboard_overview.png
    ├── portfolio_allocation.png
    └── efficient_frontier.png
```

## Run the Project Locally

### 1. Clone the repository

```bash
git clone https://github.com/paulhbrt/portofolio-opti-and-quant-risk-managment.git
cd portfolio-optimization-risk-management
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Launch the dashboard

```bash
streamlit run app.py
```

The application will open in your browser.

To explore the analytical workflow, open the Jupyter notebooks in numerical order.

## Methodological Considerations & Limitations

Several limitations should be considered when interpreting the results.

**Historical returns are not guaranteed future returns.**

Expected returns are estimated from historical observations. These estimates may be sensitive to the selected estimation period and may not accurately represent future market conditions.

**Optimization is sensitive to input assumptions.**

Small changes in expected returns or covariance estimates can lead to different portfolio allocations, particularly when optimization produces concentrated portfolios.

**Market relationships change over time.**

Asset correlations and volatility are not constant. Diversification benefits may weaken during periods of market stress.

**Risk models have limitations.**

Historical VaR depends on observed market conditions, while parametric VaR relies on a normal distribution assumption. Neither method guarantees protection against extreme future losses.

**Backtesting does not reproduce live trading perfectly.**

The rolling-window backtest includes simplified transaction costs but does not model every real-world trading constraint, such as liquidity, market impact or execution slippage.

**Dashboard historical performance is not the same as out-of-sample backtesting.**

The dashboard's historical portfolio visualizations use allocations estimated from the selected historical sample. They should therefore be interpreted separately from the chronological out-of-sample backtesting performed in Phase 7.

These limitations are important when evaluating the practical relevance of quantitative portfolio strategies.

## Future Improvements

Potential extensions include:

- Adding additional asset classes and financial instruments.
- Implementing alternative risk measures such as Expected Shortfall under parametric assumptions.
- Exploring alternative optimization objectives and robust optimization techniques.
- Introducing more realistic transaction cost and market impact models.
- Improving the rolling backtesting engine with additional rebalancing constraints.
- Adding automated unit tests for portfolio and risk calculations.
- Separating the dashboard into reusable financial calculation modules.
- Integrating the out-of-sample backtesting results directly into the dashboard.

## Key Skills Demonstrated

**Financial Data Analysis** — Collecting, cleaning and analysing historical market data.

**Statistics & Probability** — Understanding return distributions, volatility, correlations and statistical risk.

**Modern Portfolio Theory** — Applying Markowitz's framework to diversified portfolio construction.

**Numerical Optimization** — Solving constrained portfolio optimization problems using SciPy.

**Quantitative Risk Management** — Implementing and interpreting VaR, CVaR and portfolio risk indicators.

**Backtesting & Performance Evaluation** — Evaluating investment strategies out of sample and accounting for portfolio turnover and transaction costs.

**Python & Financial Engineering** — Building a reproducible quantitative analysis workflow and an interactive Streamlit application.

## Final Takeaway

This project demonstrates an end-to-end quantitative finance workflow, combining financial data analysis, portfolio theory, numerical optimization, risk management and backtesting.

Beyond implementing mathematical models, it highlights the importance of understanding their assumptions, evaluating their robustness and distinguishing historical performance from genuine out-of-sample results.

The ultimate objective is not simply to find an optimal portfolio, but to understand how quantitative methods can support more informed investment and risk management decisions.