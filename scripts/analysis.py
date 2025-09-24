import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')

# Set style for better plots
plt.style.use('seaborn-v0_8')
sns.set_palette("husl")

def load_and_preprocess_data():
    """Load and preprocess both datasets"""
    print("Loading datasets...")

    # Load historical trader data
    hist_df = pd.read_csv('data/historical_data.csv')

    # Load fear greed index data
    fear_df = pd.read_csv('data/fear_greed_index.csv')

    # Convert timestamps to datetime
    hist_df['Timestamp IST'] = pd.to_datetime(hist_df['Timestamp IST'], format='%d-%m-%Y %H:%M')
    fear_df['date'] = pd.to_datetime(fear_df['date'])

    # Convert fear greed timestamp to datetime
    fear_df['timestamp'] = pd.to_datetime(fear_df['timestamp'], unit='s')

    print(f"Historical data shape: {hist_df.shape}")
    print(f"Fear greed data shape: {fear_df.shape}")

    return hist_df, fear_df

def analyze_sentiment_distribution(fear_df):
    """Analyze the distribution of fear/greed classifications"""
    print("\n=== Sentiment Distribution Analysis ===")

    # Count classifications
    sentiment_counts = fear_df['classification'].value_counts()
    print("Sentiment distribution:")
    print(sentiment_counts)

    # Plot sentiment distribution
    plt.figure(figsize=(12, 6))
    sentiment_counts.plot(kind='bar', color='skyblue')
    plt.title('Distribution of Fear/Greed Index Classifications')
    plt.xlabel('Classification')
    plt.ylabel('Count')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('output/sentiment_distribution.png', dpi=300, bbox_inches='tight')
    plt.show()

    return sentiment_counts

def analyze_trading_performance_by_sentiment(hist_df, fear_df):
    """Analyze trading performance based on market sentiment"""
    print("\n=== Trading Performance by Sentiment Analysis ===")

    # Merge datasets based on date
    hist_df['date'] = hist_df['Timestamp IST'].dt.date
    fear_df['date'] = fear_df['date'].dt.date

    # Merge the datasets
    merged_df = pd.merge(hist_df, fear_df, on='date', how='inner')

    print(f"Merged dataset shape: {merged_df.shape}")

    # Calculate performance metrics by sentiment
    performance_by_sentiment = merged_df.groupby('classification').agg({
        'Closed PnL': ['mean', 'median', 'std', 'count'],
        'Size USD': ['mean', 'sum'],
        'Execution Price': 'mean'
    }).round(4)

    print("\nPerformance by sentiment:")
    print(performance_by_sentiment)

    # Plot average PnL by sentiment
    plt.figure(figsize=(12, 6))
    avg_pnl = merged_df.groupby('classification')['Closed PnL'].mean().sort_values()
    avg_pnl.plot(kind='bar', color='lightcoral')
    plt.title('Average Closed PnL by Market Sentiment')
    plt.xlabel('Market Sentiment')
    plt.ylabel('Average PnL')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('output/pnl_by_sentiment.png', dpi=300, bbox_inches='tight')
    plt.show()

    return merged_df, performance_by_sentiment

def analyze_trading_volume_by_sentiment(merged_df):
    """Analyze trading volume patterns by sentiment"""
    print("\n=== Trading Volume by Sentiment Analysis ===")

    volume_by_sentiment = merged_df.groupby('classification').agg({
        'Size USD': ['sum', 'mean', 'count'],
        'Size Tokens': ['sum', 'mean']
    }).round(2)

    print("\nTrading volume by sentiment:")
    print(volume_by_sentiment)

    # Plot total volume by sentiment
    plt.figure(figsize=(12, 6))
    total_volume = merged_df.groupby('classification')['Size USD'].sum().sort_values()
    total_volume.plot(kind='bar', color='lightgreen')
    plt.title('Total Trading Volume by Market Sentiment')
    plt.xlabel('Market Sentiment')
    plt.ylabel('Total Volume (USD)')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('output/volume_by_sentiment.png', dpi=300, bbox_inches='tight')
    plt.show()

    return volume_by_sentiment

def analyze_buy_sell_ratio_by_sentiment(merged_df):
    """Analyze buy/sell ratio by market sentiment"""
    print("\n=== Buy/Sell Ratio by Sentiment Analysis ===")

    # Calculate buy/sell counts by sentiment
    buy_sell_by_sentiment = merged_df.groupby(['classification', 'Side']).size().unstack(fill_value=0)
    buy_sell_ratio = (buy_sell_by_sentiment['BUY'] / buy_sell_by_sentiment['SELL']).round(3)

    print("\nBuy/Sell counts by sentiment:")
    print(buy_sell_by_sentiment)
    print("\nBuy/Sell ratio by sentiment:")
    print(buy_sell_ratio)

    # Plot buy/sell ratio
    plt.figure(figsize=(12, 6))
    buy_sell_ratio.sort_values().plot(kind='bar', color='orange')
    plt.title('Buy/Sell Ratio by Market Sentiment')
    plt.xlabel('Market Sentiment')
    plt.ylabel('Buy/Sell Ratio')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('output/buy_sell_ratio.png', dpi=300, bbox_inches='tight')
    plt.show()

    return buy_sell_by_sentiment, buy_sell_ratio

def analyze_time_patterns(merged_df):
    """Analyze trading patterns over time"""
    print("\n=== Time-based Trading Patterns ===")

    # Extract hour from timestamp
    merged_df['hour'] = merged_df['Timestamp IST'].dt.hour

    # Trading activity by hour
    hourly_activity = merged_df.groupby('hour').size()

    plt.figure(figsize=(12, 6))
    hourly_activity.plot(kind='line', marker='o', color='purple')
    plt.title('Trading Activity by Hour of Day')
    plt.xlabel('Hour')
    plt.ylabel('Number of Trades')
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig('output/hourly_activity.png', dpi=300, bbox_inches='tight')
    plt.show()

    # Trading performance by hour
    hourly_pnl = merged_df.groupby('hour')['Closed PnL'].mean()

    plt.figure(figsize=(12, 6))
    hourly_pnl.plot(kind='line', marker='o', color='red')
    plt.title('Average PnL by Hour of Day')
    plt.xlabel('Hour')
    plt.ylabel('Average PnL')
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig('output/hourly_pnl.png', dpi=300, bbox_inches='tight')
    plt.show()

    return hourly_activity, hourly_pnl

def analyze_profitable_trades_by_sentiment(merged_df):
    """Analyze characteristics of profitable trades by sentiment"""
    print("\n=== Profitable Trades Analysis ===")

    # Define profitable trades
    merged_df['is_profitable'] = merged_df['Closed PnL'] > 0

    # Profitability rate by sentiment
    profitability_by_sentiment = merged_df.groupby('classification')['is_profitable'].mean().round(4) * 100

    print("\nProfitability rate by sentiment (%):")
    print(profitability_by_sentiment)

    # Plot profitability rate
    plt.figure(figsize=(12, 6))
    profitability_by_sentiment.sort_values().plot(kind='bar', color='gold')
    plt.title('Profitability Rate by Market Sentiment')
    plt.xlabel('Market Sentiment')
    plt.ylabel('Profitability Rate (%)')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('output/profitability_rate.png', dpi=300, bbox_inches='tight')
    plt.show()

    return profitability_by_sentiment

def generate_insights_report(performance_by_sentiment, volume_by_sentiment,
                           buy_sell_ratio, profitability_by_sentiment):
    """Generate comprehensive insights report"""
    print("\n=== COMPREHENSIVE INSIGHTS REPORT ===")

    report = f"""
    MARKET SENTIMENT & TRADER PERFORMANCE ANALYSIS
    ==============================================

    DATASET OVERVIEW:
    - Historical trades: {len(hist_df):,} records
    - Fear/Greed observations: {len(fear_df):,} records
    - Merged analysis period: {merged_df['date'].min()} to {merged_df['date'].max()}

    KEY FINDINGS:

    1. SENTIMENT DISTRIBUTION:
    The market shows the following sentiment distribution:
    {fear_df['classification'].value_counts().to_string()}

    2. PERFORMANCE BY SENTIMENT:
    Average PnL varies significantly by market sentiment:
    {performance_by_sentiment['Closed PnL']['mean'].to_string()}

    3. TRADING VOLUME PATTERNS:
    Trading volume shows clear sentiment-based patterns:
    {volume_by_sentiment['Size USD']['sum'].to_string()}

    4. BUY/SELL BEHAVIOR:
    Traders show different buy/sell ratios across sentiments:
    {buy_sell_ratio.to_string()}

    5. PROFITABILITY ANALYSIS:
    Profitability rates vary by market sentiment:
    {profitability_by_sentiment.to_string()}

    STRATEGIC INSIGHTS:

    6. OPTIMAL TRADING CONDITIONS:
    - Best performance sentiment: {performance_by_sentiment['Closed PnL']['mean'].idxmax()}
    - Highest profitability: {profitability_by_sentiment.idxmax()} ({profitability_by_sentiment.max()}%)
    - Highest volume: {volume_by_sentiment['Size USD']['sum'].idxmax()}

    7. RISK CONSIDERATIONS:
    - Most volatile sentiment: {performance_by_sentiment['Closed PnL']['std'].idxmax()}
    - Lowest profitability: {profitability_by_sentiment.idxmin()} ({profitability_by_sentiment.min()}%)

    RECOMMENDATIONS:
    - Consider increasing position sizes during {performance_by_sentiment['Closed PnL']['mean'].idxmax()} periods
    - Be more cautious during {performance_by_sentiment['Closed PnL']['std'].idxmax()} periods
    - Monitor sentiment shifts as they significantly impact trading outcomes
    """

    print(report)

    # Save report to file
    with open('output/analysis_report.txt', 'w') as f:
        f.write(report)

    return report

def create_visualization_dashboard():
    """Create a comprehensive visualization dashboard"""
    print("\n=== Creating Visualization Dashboard ===")

    fig, axes = plt.subplots(2, 3, figsize=(18, 12))
    fig.suptitle('Market Sentiment & Trading Performance Dashboard', fontsize=16, fontweight='bold')

    # Plot 1: Sentiment Distribution
    fear_df['classification'].value_counts().plot(kind='bar', ax=axes[0,0], color='skyblue')
    axes[0,0].set_title('Sentiment Distribution')
    axes[0,0].tick_params(axis='x', rotation=45)

    # Plot 2: Average PnL by Sentiment
    merged_df.groupby('classification')['Closed PnL'].mean().sort_values().plot(
        kind='bar', ax=axes[0,1], color='lightcoral')
    axes[0,1].set_title('Average PnL by Sentiment')
    axes[0,1].tick_params(axis='x', rotation=45)

    # Plot 3: Trading Volume by Sentiment
    merged_df.groupby('classification')['Size USD'].sum().sort_values().plot(
        kind='bar', ax=axes[0,2], color='lightgreen')
    axes[0,2].set_title('Total Volume by Sentiment')
    axes[0,2].tick_params(axis='x', rotation=45)

    # Plot 4: Buy/Sell Ratio
    buy_sell_ratio.sort_values().plot(kind='bar', ax=axes[1,0], color='orange')
    axes[1,0].set_title('Buy/Sell Ratio by Sentiment')
    axes[1,0].tick_params(axis='x', rotation=45)

    # Plot 5: Profitability Rate
    profitability_by_sentiment.sort_values().plot(kind='bar', ax=axes[1,1], color='gold')
    axes[1,1].set_title('Profitability Rate by Sentiment')
    axes[1,1].tick_params(axis='x', rotation=45)

    # Plot 6: Hourly Activity
    merged_df.groupby('hour').size().plot(kind='line', ax=axes[1,2], marker='o', color='purple')
    axes[1,2].set_title('Trading Activity by Hour')
    axes[1,2].grid(True, alpha=0.3)

    plt.tight_layout()
    plt.savefig('output/trading_dashboard.png', dpi=300, bbox_inches='tight')
    plt.show()

    print("Dashboard saved as 'output/trading_dashboard.png'")

if __name__ == "__main__":
    print("Starting Market Sentiment & Trader Performance Analysis...")

    # Load and preprocess data
    hist_df, fear_df = load_and_preprocess_data()

    # Perform comprehensive analysis
    sentiment_counts = analyze_sentiment_distribution(fear_df)
    merged_df, performance_by_sentiment = analyze_trading_performance_by_sentiment(hist_df, fear_df)
    volume_by_sentiment = analyze_trading_volume_by_sentiment(merged_df)
    buy_sell_by_sentiment, buy_sell_ratio = analyze_buy_sell_ratio_by_sentiment(merged_df)
    hourly_activity, hourly_pnl = analyze_time_patterns(merged_df)
    profitability_by_sentiment = analyze_profitable_trades_by_sentiment(merged_df)

    # Generate insights report
    report = generate_insights_report(performance_by_sentiment, volume_by_sentiment,
                                    buy_sell_ratio, profitability_by_sentiment)

    # Create visualization dashboard
    create_visualization_dashboard()

    print("\n=== Analysis Complete ===")
    print("All results saved in the 'output/' directory:")
    print("- analysis_report.txt: Comprehensive insights report")
    print("- trading_dashboard.png: Visual dashboard")
    print("- Individual analysis plots in output/ directory")
