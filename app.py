
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import scipy.optimize as sco
import streamlit as st

st.set_page_config(
    page_title="Portfolio Analytics",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
    .stApp {
        background-color: #0B1220;
        color: #E5E7EB;
    }
    [data-testid="stHeader"] {
        background-color: #0B1220;
    }
    .block-container {
        padding-top: 2.5rem;
        padding-bottom: 3rem;
        max-width: 1500px;
    }
    h1, h2, h3 {
        color: #E8EDF5;
        font-weight: 600;
    }
    .subtitle {
        color: #91A0B7;
        font-size: 14px;
        letter-spacing: 1.5px;
        margin-bottom: 25px;
    }
    .section-title {
        color: #D6B66F;
        font-size: 13px;
        font-weight: 600;
        letter-spacing: 1.5px;
        text-transform: uppercase;
        margin-top: 20px;
        margin-bottom: 15px;
    }
    div[data-testid="stMetric"] {
        background-color: #152238;
        border: 1px solid #263750;
        padding: 18px;
        border-radius: 10px;
    }
    div[data-testid="stMetricLabel"] {
        color: #91A0B7;
    }
    div[data-testid="stMetricValue"] {
        color: #E8EDF5;
    }
    div[data-baseweb="select"] > div {
        background-color: #152238;
        border-color: #33445E;
    }
    .stButton > button {
        background-color: #C5A45E;
        color: #0B1220;
        border: none;
        border-radius: 7px;
        font-weight: 600;
    }
    .stButton > button:hover {
        background-color: #D6B66F;
        color: #0B1220;
    }
    hr {
        border-color: #263750;
    }
</style>
""", unsafe_allow_html=True)

adj_close = pd.read_csv(
    "adj_close.csv",
    index_col=0,
    parse_dates=True
)

simple_returns = adj_close.pct_change().dropna()

risk_free_rate_default = 0.02

st.title("Portfolio Analytics")
st.markdown(
    '<div class="subtitle">PORTFOLIO OPTIMIZATION & QUANTITATIVE RISK MANAGEMENT</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-title">Portfolio Configuration</div>',
    unsafe_allow_html=True
)

col1, col2, col3 = st.columns(3)

with col1:
    selected_assets = st.multiselect(
        "Select assets",
        options=list(adj_close.columns),
        default=list(adj_close.columns)
    )

with col2:
    strategy = st.selectbox(
        "Optimization strategy",
        [
            "Equal Weight",
            "Minimum Variance",
            "Maximum Sharpe",
            "Target Return"
        ]
    )

with col3:
    risk_free_rate = st.number_input(
        "Risk-free rate (%)",
        min_value=0.0,
        max_value=20.0,
        value=2.0,
        step=0.5
    ) / 100

col4, col5 = st.columns(2)

with col4:
    max_weight = st.slider(
        "Maximum allocation per asset (%)",
        min_value=10,
        max_value=100,
        value=100,
        step=5
    ) / 100

with col5:
    target_return = st.slider(
        "Target annual return (%)",
        min_value=1,
        max_value=20,
        value=10,
        step=1
    ) / 100

st.divider()

if len(selected_assets) == 0:
    st.warning("Please select at least one asset.")
    st.stop()

if len(selected_assets) * max_weight < 1:
    st.error(
        "The maximum allocation is too restrictive for the selected assets. "
        "Increase the limit or select more assets."
    )
    st.stop()

prices = adj_close[selected_assets]
returns = simple_returns[selected_assets]

mean_returns = returns.mean() * 252
covariance_matrix = returns.cov() * 252
n_assets = len(selected_assets)

bounds = tuple((0, max_weight) for _ in range(n_assets))
initial_weights = np.ones(n_assets) / n_assets

def portfolio_return(weights):
    return weights @ mean_returns

def portfolio_variance(weights):
    return weights @ covariance_matrix @ weights

def portfolio_volatility(weights):
    return np.sqrt(portfolio_variance(weights))

def negative_sharpe(weights):
    volatility = portfolio_volatility(weights)
    if volatility == 0:
        return 1e6
    return -(portfolio_return(weights) - risk_free_rate) / volatility

weight_constraints = [
    {"type": "eq", "fun": lambda weights: np.sum(weights) - 1}
]

min_variance_result = sco.minimize(
    portfolio_variance,
    initial_weights,
    method="SLSQP",
    bounds=bounds,
    constraints=weight_constraints,
    options={"maxiter": 2000, "ftol": 1e-12}
)

max_sharpe_result = sco.minimize(
    negative_sharpe,
    initial_weights,
    method="SLSQP",
    bounds=bounds,
    constraints=weight_constraints,
    options={"maxiter": 2000, "ftol": 1e-12}
)

if not min_variance_result.success or not max_sharpe_result.success:
    st.error("Portfolio optimization failed. Please check your constraints.")
    st.stop()

min_variance_weights = min_variance_result.x
max_sharpe_weights = max_sharpe_result.x
equal_weights = initial_weights.copy()

minimum_feasible_return = sum(
    sorted(mean_returns)[:n_assets]
)

minimum_feasible_return = 0
remaining = 1.0
for asset_return in sorted(mean_returns):
    allocation = min(max_weight, remaining)
    minimum_feasible_return += allocation * asset_return
    remaining -= allocation
    if remaining <= 1e-10:
        break

maximum_feasible_return = 0
remaining = 1.0
for asset_return in sorted(mean_returns, reverse=True):
    allocation = min(max_weight, remaining)
    maximum_feasible_return += allocation * asset_return
    remaining -= allocation
    if remaining <= 1e-10:
        break

target_is_feasible = (
    minimum_feasible_return <= target_return <= maximum_feasible_return
)

target_constraints = weight_constraints + [
    {
        "type": "eq",
        "fun": lambda weights: portfolio_return(weights) - target_return
    }
]

target_result = None

if target_is_feasible:
    target_result = sco.minimize(
        portfolio_variance,
        min_variance_weights,
        method="SLSQP",
        bounds=bounds,
        constraints=target_constraints,
        options={"maxiter": 2000, "ftol": 1e-12}
    )

portfolio_weights = {
    "Equal Weight": equal_weights,
    "Minimum Variance": min_variance_weights,
    "Maximum Sharpe": max_sharpe_weights
}

if target_result is not None and target_result.success:
    portfolio_weights["Target Return"] = target_result.x

if strategy == "Target Return" and "Target Return" not in portfolio_weights:
    st.error(
        "The selected target return is not feasible with the current assets "
        "and allocation constraints."
    )
    st.stop()

selected_weights = portfolio_weights[strategy]

portfolio_returns = returns @ selected_weights

annual_return = portfolio_return(selected_weights)
annual_volatility = portfolio_volatility(selected_weights)
sharpe_ratio = (
    (annual_return - risk_free_rate) / annual_volatility
    if annual_volatility > 0 else np.nan
)

downside_returns = portfolio_returns.clip(upper=0)
downside_deviation = np.sqrt(
    (downside_returns ** 2).mean()
) * np.sqrt(252)

sortino_ratio = (
    annual_return / downside_deviation
    if downside_deviation > 0 else np.nan
)

cumulative_returns = (1 + portfolio_returns).cumprod()
drawdowns = cumulative_returns / cumulative_returns.cummax() - 1
max_drawdown = drawdowns.min()

historical_var_95 = -portfolio_returns.quantile(0.05)
historical_var_99 = -portfolio_returns.quantile(0.01)

historical_cvar_95 = -portfolio_returns[
    portfolio_returns <= -historical_var_95
].mean()

historical_cvar_99 = -portfolio_returns[
    portfolio_returns <= -historical_var_99
].mean()

st.markdown(
    '<div class="section-title">Portfolio Performance & Risk</div>',
    unsafe_allow_html=True
)

metric_columns = st.columns(4)

metric_columns[0].metric(
    "Annual Return",
    f"{annual_return:.2%}"
)

metric_columns[1].metric(
    "Annual Volatility",
    f"{annual_volatility:.2%}"
)

metric_columns[2].metric(
    "Sharpe Ratio",
    f"{sharpe_ratio:.3f}"
)

metric_columns[3].metric(
    "Maximum Drawdown",
    f"{max_drawdown:.2%}"
)

risk_columns = st.columns(4)

risk_columns[0].metric("Sortino Ratio", f"{sortino_ratio:.3f}")
risk_columns[1].metric("Historical VaR 95%", f"{historical_var_95:.2%}")
risk_columns[2].metric("Historical VaR 99%", f"{historical_var_99:.2%}")
risk_columns[3].metric("Historical CVaR 95%", f"{historical_cvar_95:.2%}")

st.divider()

st.markdown(
    '<div class="section-title">Recommended Asset Allocation</div>',
    unsafe_allow_html=True
)

col1, col2 = st.columns([1, 1])

with col1:
    fig, ax = plt.subplots(figsize=(7, 5))
    fig.patch.set_facecolor("#0B1220")
    ax.set_facecolor("#0B1220")

    colors = [
        "#D6B66F",
        "#4787C7",
        "#6F91A9",
        "#A5B5C8",
        "#8B79AD",
        "#4EAD9A",
        "#C77C70"
    ]

    ax.pie(
        selected_weights,
        labels=selected_assets,
        autopct=lambda value: f"{value:.1f}%" if value > 1 else "",
        startangle=90,
        colors=colors[:n_assets],
        wedgeprops={"width": 0.42, "edgecolor": "#0B1220"}
    )

    ax.set_title(
        f"{strategy} Allocation",
        color="#E8EDF5",
        pad=15
    )

    st.pyplot(fig)
    plt.close(fig)

with col2:
    allocation_df = pd.DataFrame({
        "Asset": selected_assets,
        "Weight": selected_weights
    }).sort_values("Weight", ascending=False)

    fig, ax = plt.subplots(figsize=(7, 5))
    fig.patch.set_facecolor("#0B1220")
    ax.set_facecolor("#0B1220")

    ax.barh(
        allocation_df["Asset"],
        allocation_df["Weight"] * 100,
        color="#C5A45E"
    )

    ax.set_xlabel("Allocation (%)", color="#E8EDF5")
    ax.set_title("Asset Weights", color="#E8EDF5")
    ax.tick_params(colors="#E8EDF5")
    ax.invert_yaxis()
    ax.grid(axis="x", alpha=0.2)

    st.pyplot(fig)
    plt.close(fig)

st.divider()

st.markdown(
    '<div class="section-title">Efficient Frontier</div>',
    unsafe_allow_html=True
)

frontier_returns = []
frontier_volatilities = []

minimum_variance_return = portfolio_return(min_variance_weights)

target_grid = np.linspace(
    minimum_variance_return,
    maximum_feasible_return,
    30
)

for frontier_target in target_grid:
    frontier_constraints = weight_constraints + [
        {
            "type": "eq",
            "fun": lambda weights, target=frontier_target:
                portfolio_return(weights) - target
        }
    ]

    result = sco.minimize(
        portfolio_variance,
        min_variance_weights,
        method="SLSQP",
        bounds=bounds,
        constraints=frontier_constraints,
        options={"maxiter": 1500, "ftol": 1e-10}
    )

    if result.success:
        frontier_returns.append(portfolio_return(result.x))
        frontier_volatilities.append(portfolio_volatility(result.x))

fig, ax = plt.subplots(figsize=(12, 5))
fig.patch.set_facecolor("#0B1220")
ax.set_facecolor("#0B1220")

ax.plot(
    np.array(frontier_volatilities) * 100,
    np.array(frontier_returns) * 100,
    color="#D6B66F",
    linewidth=2,
    label="Efficient Frontier"
)

ax.scatter(
    annual_volatility * 100,
    annual_return * 100,
    color="#4787C7",
    s=100,
    label="Selected Portfolio",
    zorder=5
)

ax.set_xlabel("Annual Volatility (%)", color="#E8EDF5")
ax.set_ylabel("Annual Return (%)", color="#E8EDF5")
ax.set_title("Risk-Return Relationship", color="#E8EDF5")
ax.tick_params(colors="#E8EDF5")
ax.grid(alpha=0.2)
ax.legend(facecolor="#152238", labelcolor="#E8EDF5")

st.pyplot(fig)
plt.close(fig)

st.divider()

st.markdown(
    '<div class="section-title">Strategy Comparison</div>',
    unsafe_allow_html=True
)

comparison_results = {}

for name, weights in portfolio_weights.items():
    strategy_returns = returns @ weights

    strategy_annual_return = strategy_returns.mean() * 252
    strategy_volatility = strategy_returns.std() * np.sqrt(252)

    strategy_sharpe = (
        (strategy_annual_return - risk_free_rate) / strategy_volatility
        if strategy_volatility > 0 else np.nan
    )

    strategy_var = -strategy_returns.quantile(0.05)

    comparison_results[name] = {
        "Annual Return": strategy_annual_return,
        "Annual Volatility": strategy_volatility,
        "Sharpe Ratio": strategy_sharpe,
        "VaR 95%": strategy_var
    }

comparison_df = pd.DataFrame(comparison_results).T

comparison_col1, comparison_col2 = st.columns(2)

with comparison_col1:
    fig, ax = plt.subplots(figsize=(8, 5))
    fig.patch.set_facecolor("#0B1220")
    ax.set_facecolor("#0B1220")

    comparison_df["Annual Return"].mul(100).plot(
        kind="bar",
        ax=ax,
        color="#C5A45E"
    )

    ax.set_title("Annual Return Comparison", color="#E8EDF5")
    ax.set_ylabel("Return (%)", color="#E8EDF5")
    ax.tick_params(colors="#E8EDF5", axis="both")
    ax.grid(axis="y", alpha=0.2)

    st.pyplot(fig)
    plt.close(fig)

with comparison_col2:
    fig, ax = plt.subplots(figsize=(8, 5))
    fig.patch.set_facecolor("#0B1220")
    ax.set_facecolor("#0B1220")

    comparison_df["Annual Volatility"].mul(100).plot(
        kind="bar",
        ax=ax,
        color="#4787C7"
    )

    ax.set_title("Annual Volatility Comparison", color="#E8EDF5")
    ax.set_ylabel("Volatility (%)", color="#E8EDF5")
    ax.tick_params(colors="#E8EDF5", axis="both")
    ax.grid(axis="y", alpha=0.2)

    st.pyplot(fig)
    plt.close(fig)

st.dataframe(
    comparison_df.style.format({
        "Annual Return": "{:.2%}",
        "Annual Volatility": "{:.2%}",
        "Sharpe Ratio": "{:.3f}",
        "VaR 95%": "{:.2%}"
    }),
    use_container_width=True
)

st.divider()

st.markdown(
    '<div class="section-title">Historical Portfolio Performance</div>',
    unsafe_allow_html=True
)

fig, ax = plt.subplots(figsize=(13, 6))
fig.patch.set_facecolor("#0B1220")
ax.set_facecolor("#0B1220")

for name, weights in portfolio_weights.items():
    historical_portfolio_returns = returns @ weights
    growth = (1 + historical_portfolio_returns).cumprod()

    ax.plot(
        growth.index,
        growth,
        label=name,
        linewidth=1.8
    )

ax.set_title("Growth of 1€ Invested", color="#E8EDF5")
ax.set_xlabel("Date", color="#E8EDF5")
ax.set_ylabel("Portfolio Value (€)", color="#E8EDF5")
ax.tick_params(colors="#E8EDF5")
ax.grid(alpha=0.2)
ax.legend(facecolor="#152238", labelcolor="#E8EDF5")

st.pyplot(fig)
plt.close(fig)

st.caption(
    "Historical estimates based on daily adjusted closing prices. "
    "Annualization uses 252 trading days. "
    "VaR and CVaR are calculated using historical daily returns."
)
