import streamlit as st
import yfinance as yf
import matplotlib.pyplot as plt

st.title("My Crypto & Stock Dashboard")

asset = st.selectbox("Choose an asset:", [
    "BTC-USD", "ETH-USD", "SOL-USD", "AAPL", "TSLA"
])

period = st.selectbox("Choose a time period:", [
    "7d", "30d", "90d", "180d", "1y"
])

ma = st.checkbox("Show 30-day Moving Average", value=True)

data = yf.download(asset, period=period)['Close'].squeeze()

fig, ax = plt.subplots(figsize=(12, 5))
ax.plot(data, label=asset, color="orange", linewidth=1.5)

if ma:
    ax.plot(data.rolling(window=30).mean(), 
            label="30-day Average", 
            color="blue", 
            linewidth=2)

ax.set_title(f"{asset} - Last {period}")
ax.set_ylabel("Price in USD")
ax.legend()
ax.grid(True, alpha=0.3)

st.pyplot(fig)

st.subheader("Raw Data")
st.dataframe(data.tail(10))