# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Running the dashboard

```bash
streamlit run dashboard.py
```

## Running notebooks

```bash
jupyter notebook
```

## Key dependencies

- `yfinance` — fetches historical OHLCV data from Yahoo Finance
- `matplotlib` — charting
- `streamlit` — interactive web dashboard

## Project structure

This is a learning-oriented trading analysis project. The work lives in two forms:

- **Jupyter notebooks** (`first_chart.ipynb`, `exercise1–3.ipynb`) — exploratory exercises building up from single-asset price charts to multi-asset subplots, moving averages, and a simple portfolio value tracker
- **`dashboard.py`** — a Streamlit app that wraps the patterns from the notebooks into an interactive UI (asset picker, time period picker, optional 30-day MA overlay)

Empty directories (`dashboards/`, `data/`, `notebooks/`, `strategies/`) are scaffolding for future work.

## Data pattern

All data is fetched live via `yfinance`. The standard pattern throughout the codebase is:

```python
data = yf.download("BTC-USD", period="90d")['Close'].squeeze()
```

`.squeeze()` is needed to convert the single-column DataFrame to a plain Series before arithmetic or rolling operations.
