import pandas as pd
import plotly.graph_objects as go

# 1. Read CSV File

file_path = "StockDataBANKBARODA_1.csv"   # Change path if needed
df = pd.read_csv(file_path)

# 2. Preprocess Data

# Convert Date column to datetime
df['Date'] = pd.to_datetime(df['Date'])

# Set Date as index (optional)
df.set_index('Date', inplace=True)

# 3. Create Candlestick Chart

fig = go.Figure(data=[
    go.Candlestick(
        x=df.index,
        open=df['Open'],
        high=df['High'],
        low=df['Low'],
        close=df['Close']
    )
])

# 4. Customize Chart

fig.update_layout(
    title="Bank of Baroda Stock Price – Candlestick Chart",
    xaxis_title="Date",
    yaxis_title="Price (INR)",
    xaxis_rangeslider_visible=False,
    template="plotly_dark"
)

# 5. Save as Interactive HTML

output_file = "Bank_of_Baroda_Candlestick.html"
fig.write_html(output_file)

print("Candlestick chart saved as:", output_file)

# 6. Display the Plot

fig.show()