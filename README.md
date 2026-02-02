# 📊 Data-Driven Stock Analysis – Nifty 50 (Capstone Project)

This is a complete end-to-end data analytics project analyzing Nifty 50 stock performance using Python, SQL, Streamlit, and data visualization tools.

## 🎯 Project Overview

This capstone project demonstrates:
- **Data Analysis**: Comprehensive analysis of Nifty 50 stocks
- **Database Design**: SQL schema for stock market data
- **Data Processing**: Python scripts for data transformation and aggregation
- **Interactive Dashboard**: Streamlit-based web application for visualization
- **Key Metrics**: Yearly returns, volatility analysis, and correlation studies

## 📁 Project Structure

```
.
├── README.md                    # Project documentation
├── requirements.txt             # Python dependencies
├── .gitignore                   # Git ignore rules
├── scripts/
│   └── analysis_full.py        # Main analysis script
├── sql/
│   └── schema.sql              # Database schema
└── streamlit_app/
    └── app.py                  # Streamlit dashboard application
```

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- pip package manager
- MySQL (optional, for database features)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/Data_Driven_Stock_Analysis.git
   cd Data_Driven_Stock_Analysis
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

### Running the Project

#### Option 1: Run Analysis Script
```bash
python scripts/analysis_full.py
```
This script processes stock data and generates:
- `data/summary.csv` - Stock summary with returns and volatility
- `data/correlation.csv` - Correlation matrix between stocks

#### Option 2: View Interactive Dashboard
```bash
streamlit run streamlit_app/app.py
```
Access the dashboard at `http://localhost:8501`

## 📊 Dashboard Features

The Streamlit dashboard displays:
- **Top 10 Gainers**: Best performing stocks by yearly returns
- **Top 10 Losers**: Worst performing stocks
- **Volatility Analysis**: Stock volatility rankings
- **Correlation Heatmap**: Stock price correlations

## 🗄️ Database Schema

The project includes a SQL schema for storing stock data:

```sql
CREATE TABLE stocks (
    date DATE,
    stock VARCHAR(20),
    open FLOAT,
    high FLOAT,
    low FLOAT,
    close FLOAT,
    volume BIGINT,
    daily_return FLOAT
);
```

## 📋 File Descriptions

### `scripts/analysis_full.py`
Main analysis script that:
- Reads processed CSV files from `data/processed_csv/`
- Calculates yearly returns and volatility for each stock
- Computes correlation matrix between stock prices
- Exports summary statistics and correlation data

### `streamlit_app/app.py`
Interactive dashboard featuring:
- Stock performance metrics
- Volatility rankings
- Correlation heatmap visualization
- Responsive layout with multiple sections

### `sql/schema.sql`
Database table definition for storing:
- Daily OHLCV data (Open, High, Low, Close, Volume)
- Daily returns calculation
- Multi-stock tracking capability

## 📦 Dependencies

- **pandas** - Data manipulation and analysis
- **numpy** - Numerical computing
- **matplotlib** - Static visualization
- **seaborn** - Statistical data visualization
- **sqlalchemy** - Database ORM
- **pymysql** - MySQL database adapter
- **streamlit** - Web app framework
- **pyyaml** - YAML configuration support

## 🔄 Workflow

1. **Data Preparation**: Place processed stock CSV files in `data/processed_csv/`
2. **Analysis**: Run `analysis_full.py` to generate summary metrics
3. **Visualization**: Launch Streamlit app to explore data interactively
4. **Database**: Optionally load data into MySQL using the provided schema

## 📈 Key Metrics

- **Yearly Return**: `(Close_Final - Close_Initial) / Close_Initial`
- **Volatility**: Standard deviation of daily returns
- **Correlation**: Pearson correlation between stock prices

## 🎓 Learning Outcomes

This project covers:
- End-to-end data pipeline development
- Database design and normalization
- Python data analysis libraries
- Web application development with Streamlit
- Data visualization best practices

## 📝 Notes

- Ensure data files are placed in the correct directory structure
- The dashboard requires pre-processed CSV files to run
- Daily returns are calculated from the closing prices
- Correlation analysis includes all stocks in the dataset

## 🤝 Contributing

Contributions are welcome! Please feel free to:
- Report bugs
- Suggest improvements
- Submit pull requests

## 📄 License

This project is provided as-is for educational purposes.

## 👨‍💻 Author

Created as a capstone project demonstrating data analytics expertise.

---

**Last Updated**: February 2026

For questions or support, please refer to the project documentation or create an issue in the repository.
