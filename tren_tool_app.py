from pytrends.request import TrendReq
import pandas as pd
import matplotlib.pyplot as plt
import datetime
import os

# Initialize pytrends
pytrends = TrendReq(hl='en-US', tz=360)

# === Function to fetch Google Trends data ===
def fetch_trend_data(keyword, timeframe='today 5-y', geo=''):
    pytrends.build_payload([keyword], timeframe=timeframe, geo=geo)
    data = pytrends.interest_over_time()
    if not data.empty:
        data = data.drop(columns=["isPartial"])
    return data

# === Function to save historical trend data ===
def save_data(keyword, data):
    filename = f"trend_data_{keyword.lower().replace(' ', '_')}.csv"
    if os.path.exists(filename):
        old_data = pd.read_csv(filename, index_col=0, parse_dates=True)
        combined = pd.concat([old_data, data]).sort_index().drop_duplicates()
    else:
        combined = data
    combined.to_csv(filename)
    return filename

# === Function to compare recent vs. past trend ===
def compare_trends(keyword):
    filename = f"trend_data_{keyword.lower().replace(' ', '_')}.csv"
    if not os.path.exists(filename):
        print(f"No historical data found for '{keyword}'. Please run a fetch first.")
        return

    df = pd.read_csv(filename, index_col=0, parse_dates=True)

    # Define two periods for comparison
    midpoint = len(df) // 2
    old_period = df.iloc[:midpoint]
    new_period = df.iloc[midpoint:]

    old_avg = old_period[keyword].mean()
    new_avg = new_period[keyword].mean()

    change = new_avg - old_avg
    percent_change = (change / old_avg) * 100 if old_avg != 0 else 0

    print(f"--- Trend Comparison for '{keyword}' ---")
    print(f"Old Avg: {old_avg:.2f}")
    print(f"New Avg: {new_avg:.2f}")
    print(f"Change: {change:.2f}")
    print(f"Percent Change: {percent_change:.2f}%")

    # Plot
    df[keyword].plot(title=f"Google Trend Over Time: {keyword}", figsize=(10, 5))
    plt.ylabel("Search Interest")
    plt.grid(True)
    plt.tight_layout()
    plt.savefig(f"{keyword}_trend_chart.png")
    plt.show()

# === User Input Simulation ===
def run_trend_analysis():
    print("🔍 AI Trend Comparison Tool")
    keyword = input("Enter keyword to analyze: ")
    print("Fetching data from Google Trends...")
    data = fetch_trend_data(keyword)

    if data.empty:
        print("No data found. Try a different keyword.")
        return

    save_data(keyword, data)
    compare_trends(keyword)

# Run the tool
if __name__ == "__main__":
    run_trend_analysis()
