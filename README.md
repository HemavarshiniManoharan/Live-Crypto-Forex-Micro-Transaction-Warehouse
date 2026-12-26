# 📈 Live Crypto & Forex Micro-Transaction Warehouse

### 1. Project Title

📈 **Live Crypto & Forex Micro-Transaction Warehouse**

A data engineering and analytics project developed using Python, MySQL, and Power BI to collect, store, process, and analyze cryptocurrency and foreign exchange market data through financial APIs.

---

### 2. Short Description

The Live Crypto & Forex Micro-Transaction Warehouse is a centralized financial data warehouse designed to capture cryptocurrency and forex market information from multiple external APIs.

The project integrates the Binance API for cryptocurrency market data and the Twelve Data API for foreign exchange rates. Python scripts automate periodic data collection, process incoming market records, and store them in a structured MySQL database.

SQL is used to perform financial market analysis, including trading volume analysis, cryptocurrency market share, hourly price spreads, and forex exchange rate comparisons. Power BI is integrated with MySQL to develop interactive dashboards for visualizing market performance and trends.

---

### 3. Tech Stack

- 🐍 **Python** – Used for API integration, data collection, and automation.
- 🔌 **Binance API** – Used to collect cryptocurrency market data.
- 💱 **Twelve Data API** – Used to retrieve forex exchange rates.
- 🐼 **Pandas** – Used for data processing and manipulation.
- 🗄️ **MySQL** – Used as the centralized database for storing financial market records.
- 🔗 **SQLAlchemy** – Used to establish database connections and manage data insertion.
- 📊 **SQL** – Used for querying, aggregation, and financial data analysis.
- 📈 **Power BI** – Used to develop interactive financial analytics dashboards.
- 📓 **Jupyter Notebook / Python Environment** – Used for development and testing.

---

### 4. Data Sources

The project integrates two financial APIs:

**1. Binance API – Cryptocurrency Market Data**

Used to collect cryptocurrency ticker information for 10 trading pairs:

- BTC/USDT – Bitcoin / Tether
- ETH/USDT – Ethereum / Tether
- SOL/USDT – Solana / Tether
- BNB/USDT – BNB / Tether
- XRP/USDT – XRP / Tether
- ADA/USDT – Cardano / Tether
- DOGE/USDT – Dogecoin / Tether
- TRX/USDT – TRON / Tether
- LINK/USDT – Chainlink / Tether
- USDC/USDT – USD Coin / Tether

**2. Twelve Data API – Foreign Exchange Data**

Used to collect exchange rate information for five currency pairs:

- EUR/USD – Euro / US Dollar
- GBP/USD – British Pound / US Dollar
- USD/JPY – US Dollar / Japanese Yen
- USD/INR – US Dollar / Indian Rupee
- AUD/USD – Australian Dollar / US Dollar

The project also maintains historical market records for analysis.

---

### 5. Features

- 🔌 Multiple Financial API Integration
- 📥 Automated Market Data Collection
- ₿ Cryptocurrency Data Collection
- 💱 Forex Exchange Rate Collection
- ⏱️ Periodic Data Fetching (15-Second Intervals for Crypto)
- ⚙️ Python Data Processing and Automation
- 🗄️ MySQL Database Design
- 📂 Structured Financial Data Storage
- 📊 SQL-Based Market Analysis
- 📈 Cryptocurrency Trading Volume Analysis
- 💹 Cryptocurrency Market Share Analysis
- 🕒 Hourly Price Spread Analysis
- 💱 Forex Exchange Rate Comparison
- 📉 Historical Market Trend Analysis
- 📊 Power BI Dashboard Development
- 🎯 Interactive Financial Data Visualization

---

### Business Problem

Cryptocurrency and foreign exchange markets generate large amounts of financial data that change frequently.

Collecting information from different financial sources, maintaining historical records, and analyzing market movements can be challenging without a centralized data management system.

This project addresses the problem by integrating multiple financial APIs, automating data collection, storing the information in a structured MySQL database, and presenting meaningful insights through Power BI dashboards.

### Goal of the Project

The goal is to develop a centralized financial data warehouse that collects cryptocurrency and forex market information, maintains historical records, performs SQL-based analysis, and provides interactive visualizations to understand financial market movements.

### Key Analysis Areas

- Cryptocurrency Market Data Collection
- Forex Exchange Rate Collection
- API Integration and Automation
- Financial Data Processing
- MySQL Database Management
- Top Cryptocurrency Analysis by Trading Volume
- Cryptocurrency Market Share Analysis
- Hourly Price Spread Calculation
- Forex Currency Pair Comparison
- Historical Market Data Analysis
- Power BI Dashboard Development
- Financial Market Trend Visualization

### Key Outcomes & Insights

The project demonstrates:

- Successful integration of Binance and Twelve Data APIs.
- Automated collection of data for 10 cryptocurrency trading pairs.
- Collection of forex exchange rate data for five currency pairs.
- Development of a centralized MySQL financial data warehouse.
- Implementation of periodic cryptocurrency data collection at 15-second intervals.
- SQL-based analysis of trading volumes, market shares, and price spreads.
- Comparison of multiple forex exchange rates.
- Integration of MySQL with Power BI for interactive reporting.
- Practical application of Python automation, database management, SQL analytics, and business intelligence.

---

## 📁 Project Files

The project structure can be organized as follows:

```text
Crypto_Warehouse/
│
├── src/
│   ├── crypto_data_collection.py
│   ├── forex_data_collection.py
│   └── data_processing.py
│
├── sql/
│   └── analysis_queries.sql
│
├── powerbi/
│   └── crypto_forex_dashboard.pbix
│
├── README.md
└── requirements.txt
```

*Note: Adjust the filenames and folders to match your actual repository.*

---

## ▶️ How to Run

1. Clone or download the project repository.
2. Install the required Python libraries.
3. Configure the Binance API and Twelve Data API credentials where required.
4. Create the MySQL database named `CRYPTO_WAREHOUSE`.
5. Configure the database connection using SQLAlchemy.
6. Run the cryptocurrency data collection script.
7. Run the forex data collection script.
8. Allow the scripts to collect and store market records in MySQL.
9. Execute SQL queries to perform financial market analysis.
10. Connect the MySQL database to Power BI.
11. Open the Power BI dashboard to explore cryptocurrency and forex market insights.

---

## 📊 Project Preview

The Power BI dashboard includes visualizations for:

- Cryptocurrency market overview.
- Top cryptocurrencies based on trading volume.
- Cryptocurrency market share distribution.
- Hourly cryptocurrency price spreads.
- Forex currency pair comparisons.
- Historical market price trends.

These visualizations demonstrate how raw financial market data can be transformed into meaningful analytical insights.

---

## 🛠️ Tools Used

**Python | Binance API | Twelve Data API | Pandas | MySQL | SQL | SQLAlchemy | Power BI | API Integration | Data Engineering | Data Analytics | Data Visualization | Financial Market Analysis**

---

## 👩‍💻 Author

**Hemavarshini Manoharan**

[GitHub](https://github.com/HemavarshiniManoharan) | [LinkedIn](https://www.linkedin.com/in/hemavarshini-m-1b95072b3/)
