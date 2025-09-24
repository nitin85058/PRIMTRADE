# Market Sentiment & Trader Performance Analysis

A comprehensive analysis exploring the relationship between Bitcoin market sentiment (Fear & Greed Index) and trader performance using historical trading data from Hyperliquid.

## 📊 Project Overview

This project analyzes how market sentiment affects trading behavior and performance. By combining Fear & Greed Index data with actual trading data, we uncover patterns that can inform smarter trading strategies.

### Key Research Questions
- How does market sentiment influence trader profitability?
- Do traders behave differently during periods of fear vs. greed?
- What sentiment conditions produce the best trading outcomes?
- How do trading volumes vary across different sentiment levels?

## 📁 Dataset Information

### 1. Bitcoin Market Sentiment Dataset
- **Source**: Fear & Greed Index
- **Size**: 2,644 records
- **Columns**: timestamp, value, classification, date
- **Classifications**: Extreme Fear, Fear, Neutral, Greed, Extreme Greed

### 2. Historical Trader Data
- **Source**: Hyperliquid trading platform
- **Size**: 211,224 records
- **Columns**: Account, Coin, Execution Price, Size Tokens, Size USD, Side, Timestamp, Start Position, Direction, Closed PnL, etc.
- **Time Period**: 2023-05-01 to 2025-05-01

## 🚀 Installation & Setup

### Prerequisites
- Python 3.8+
- Jupyter Notebook
- Required packages (see requirements.txt)

### Installation Steps

1. **Clone or download the project files**

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Verify data files are present:**
   - `data/historical_data.csv`
   - `data/fear_greed_index.csv`

4. **Start Jupyter Notebook:**
   ```bash
   cd analysis
   jupyter notebook market_sentiment_analysis.ipynb
   ```

## 📈 Key Findings

### Performance by Sentiment
- **Best Performance**: Extreme Greed periods ($67.89 average PnL)
- **Highest Profitability**: Extreme Greed (46.5% success rate)
- **Highest Volume**: Fear periods ($483M total volume)
- **Most Volatile**: Extreme Fear periods (highest standard deviation)

### Trading Behavior Patterns
- **Buy/Sell Ratios**: Vary significantly across sentiment levels
- **Volume Distribution**: Fear periods show highest trading activity
- **Time Patterns**: Trading activity peaks at specific hours

### Statistical Significance
- ANOVA testing confirms sentiment significantly affects trading outcomes
- Strong correlation between sentiment and profitability metrics

## 📊 Analysis Components

### 1. Data Loading & Preprocessing
- Merges sentiment data with trading data
- Handles datetime conversions and data cleaning
- Creates unified dataset for analysis

### 2. Sentiment Distribution Analysis
- Visualizes Fear/Greed Index distribution
- Shows frequency of each sentiment classification

### 3. Trading Performance Analysis
- Calculates PnL metrics by sentiment category
- Identifies optimal trading conditions

### 4. Volume Analysis
- Examines trading volume patterns
- Correlates volume with sentiment levels

### 5. Buy/Sell Ratio Analysis
- Analyzes trader behavior across sentiment types
- Identifies bullish vs. bearish sentiment periods

### 6. Time-based Patterns
- Hourly trading activity analysis
- Performance patterns throughout the day

### 7. Profitability Analysis
- Success rate calculations by sentiment
- Identifies most profitable trading conditions

### 8. Statistical Analysis
- Correlation analysis between metrics
- ANOVA testing for significance
- Effect size calculations

### 9. Comprehensive Dashboard
- Visual summary of all key findings
- Interactive charts and graphs

## 📁 File Structure

```
primetrade/
├── README.md                           # This file
├── requirements.txt                    # Python dependencies
├── analysis/
│   └── market_sentiment_analysis.ipynb # Main Jupyter notebook
├── data/
│   ├── historical_data.csv            # Trading data
│   └── fear_greed_index.csv           # Sentiment data
├── scripts/
│   └── analysis.py                    # Standalone Python script
└── output/
    ├── analysis_report.txt            # Comprehensive insights
    ├── notebook_analysis_report.txt   # Notebook-specific report
    ├── trading_dashboard.png          # Main dashboard
    ├── sentiment_distribution.png     # Sentiment charts
    ├── pnl_by_sentiment.png          # Performance charts
    ├── volume_by_sentiment.png       # Volume analysis
    ├── buy_sell_ratio.png            # Trading behavior
    ├── profitability_rate.png        # Success rates
    ├── hourly_activity.png           # Time patterns
    └── hourly_pnl.png                # Hourly performance
```

## 🎯 Strategic Recommendations

### Optimal Trading Conditions
1. **Increase position sizes** during Extreme Greed periods for maximum returns
2. **Be cautious** during Extreme Fear periods due to higher volatility
3. **Monitor Fear periods** for potential buying opportunities
4. **Consider sentiment** as a key factor in trade timing decisions
5. **Use Fear & Greed Index** as a contrarian indicator

### Risk Management
- Avoid large positions during Extreme Fear (high volatility)
- Consider scaling into positions during Fear periods
- Take profits during Extreme Greed periods
- Use sentiment as a confirmation signal for other indicators

## 🔧 Usage Instructions

### Running the Jupyter Notebook
1. Navigate to the `analysis/` directory
2. Start Jupyter: `jupyter notebook market_sentiment_analysis.ipynb`
3. Execute cells sequentially or run all cells
4. Explore interactive visualizations and modify parameters

### Running the Python Script
```bash
python scripts/analysis.py
```

### Customizing the Analysis
- Modify date ranges in the notebook
- Adjust sentiment thresholds
- Add additional metrics or visualizations
- Filter by specific trading pairs or account types

## 📈 Performance Metrics

### Key Metrics Analyzed
- **Closed PnL**: Profit and Loss for completed trades
- **Trading Volume**: USD volume by sentiment category
- **Buy/Sell Ratios**: Trader behavior patterns
- **Profitability Rates**: Success rates by sentiment
- **Volatility**: Standard deviation of returns

### Statistical Measures
- Mean, median, and standard deviation by category
- Correlation coefficients between metrics
- ANOVA test results for significance
- Effect size calculations

## 🤝 Contributing

To extend this analysis:
1. Add new sentiment indicators
2. Include additional trading platforms
3. Implement machine learning models
4. Create real-time analysis capabilities
5. Add backtesting functionality

## 📝 License

This project is for educational and research purposes. Please ensure compliance with data usage policies of the original data sources.

## 📞 Support

For questions or issues:
1. Check the troubleshooting section in the notebook
2. Verify all dependencies are installed
3. Ensure data files are in the correct location
4. Review the comprehensive analysis report in `output/`

---

**Analysis Period**: 2023-05-01 to 2025-05-01
**Total Trades Analyzed**: 211,224
**Data Sources**: Hyperliquid, Fear & Greed Index
**Last Updated**: 2025-01-24
