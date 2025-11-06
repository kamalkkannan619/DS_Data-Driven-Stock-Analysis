import streamlit as st
import yfinance as yf
import matplotlib.pyplot as plt

st.title("📈 Apple Stock Dashboard")

# Pull data
ticker = st.selectbox("Choose a stock:", ["AAPL", "MSFT", "GOOGL", "TSLA", "INFY"])
stock = yf.Ticker(ticker)
df = stock.history(period='1y')
df['MA20'] = df['Close'].rolling(window=20).mean()
# Moving Average Graph
st.subheader("Moving Average (20-day)")
fig_ma, ax_ma = plt.subplots()
ax_ma.plot(df['Close'], label='Closing Price', color='blue')
ax_ma.plot(df['MA20'], label='MA20', color='green')
ax_ma.set_xlabel("Date")
ax_ma.set_ylabel("Price (USD)")
ax_ma.set_title(f"{ticker} Closing Price vs MA20")
ax_ma.grid(True)
ax_ma.legend()
st.pyplot(fig_ma)

# Show basic info
st.subheader("First 5 Rows")
st.dataframe(df.head())

st.subheader("Statistical Summary")
st.write(df.describe())

# Plot closing price
st.subheader("Closing Price Trend")
fig, ax = plt.subplots()
ax.plot(df['Close'], label='Closing Price', color='blue')
ax.set_xlabel("Date")
ax.set_ylabel("Price (USD)")
ax.set_title("Apple Closing Price (1Y)")
ax.grid(True)
ax.legend()
st.pyplot(fig)
# Volume Graph
st.subheader("Volume Trend")
fig_vol, ax_vol = plt.subplots()
ax_vol.plot(df['Volume'], label='Volume', color='orange')
ax_vol.set_xlabel("Date")
ax_vol.set_ylabel("Volume")
ax_vol.set_title(f"{ticker} Volume Over Time")
ax_vol.grid(True)
ax_vol.legend()
st.pyplot(fig_vol)

# Moving Average Graph
st.subheader("Moving Average (20-day)")
df['MA20'] = df['Close'].rolling(window=20).mean()
fig_ma, ax_ma = plt.subplots()
ax_ma.plot(df['Close'], label='Closing Price', color='blue')
ax_ma.plot(df['MA20'], label='MA20', color='green')
ax_ma.set_xlabel("Date")
ax_ma.set_ylabel("Price (USD)")
ax_ma.set_title(f"{ticker} Closing Price vs MA20")
ax_ma.grid(True)
ax_ma.legend()
st.pyplot(fig_ma)

fig_ma, ax_ma = plt.subplots()
ax_ma.plot(df['Close'], label='Closing Price', color='blue')
ax_ma.plot(df['MA20'], label='MA20', color='green')
ax_ma.set_xlabel("Date")
ax_ma.set_ylabel("Price (USD)")
ax_ma.set_title(f"{ticker} Closing Price vs MA20")
ax_ma.grid(True)
ax_ma.legend()
st.pyplot(fig_ma)
# 📬 Query Submission Form
st.subheader("📬 Submit Your Query")

name = st.text_input("Your Name")
email = st.text_input("Your Email")
query = st.text_area("Your Query")

if st.button("Submit"):
    st.success(f"Thanks {name}, your query has been received!")
