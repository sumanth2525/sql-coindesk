# CoinDesk Bitcoin Price Dashboard

A Python Flask dashboard application that pulls Bitcoin price data from the CoinDesk API and stores it in a SQL Server database. Perfect for practicing SQL queries on real-time cryptocurrency data.

## Features

- 📊 Interactive dashboard with real-time statistics
- 📥 One-click button to pull data from CoinDesk API
- 💾 Stores data in SQL Server with 20 columns
- 🔄 Refresh functionality to view latest data
- 📈 Statistics display (total records, latest rate, average, min, max)

## Database Structure

The main table `bitcoin_prices` contains 20 columns:
1. `id` - Primary key (auto-increment)
2. `record_timestamp` - When the record was inserted
3. `time_updated` - API update time (string)
4. `time_updated_iso` - API update time (datetime)
5. `time_updated_uk` - API update time (UK format)
6. `chart_name` - Chart name from API
7. `disclaimer` - API disclaimer text
8. `usd_code` - USD currency code
9. `usd_symbol` - USD symbol
10. `usd_rate` - USD rate (string)
11. `usd_rate_float` - USD rate (numeric)
12. `usd_description` - USD description
13. `gbp_code` - GBP currency code
14. `gbp_symbol` - GBP symbol
15. `gbp_rate` - GBP rate (string)
16. `gbp_rate_float` - GBP rate (numeric)
17. `gbp_description` - GBP description
18. `eur_code` - EUR currency code
19. `eur_symbol` - EUR symbol
20. `eur_rate` - EUR rate (string)
21. `eur_rate_float` - EUR rate (numeric)
22. `eur_description` - EUR description

## Setup Instructions

### 1. Database Setup

1. Open SQL Server Management Studio (SSMS)
2. Connect to your SQL Server instance (`SUMANTH\SQLEXPRESS`)
3. Open and run the `database_setup.sql` script
4. This will create the `CoinDeskDB` database and `bitcoin_prices` table

### 2. Python Environment Setup

1. Install Python 3.8 or higher
2. Install required packages:
   ```bash
   pip install -r requirements.txt
   ```

### 3. ODBC Driver

Make sure you have the ODBC Driver for SQL Server installed. If not:
- Download from: https://docs.microsoft.com/en-us/sql/connect/odbc/download-odbc-driver-for-sql-server
- Common drivers: `ODBC Driver 17 for SQL Server` or `ODBC Driver 13 for SQL Server`
- Update the `DRIVER` variable in `app.py` if you have a different version

### 4. Configuration

If your SQL Server connection details differ, update the following in `app.py`:
```python
SERVER = 'SUMANTH\\SQLEXPRESS'  # Your server name
DATABASE = 'CoinDeskDB'         # Database name
DRIVER = '{ODBC Driver 17 for SQL Server}'  # Your ODBC driver
```

### 5. Run the Application

```bash
python app.py
```

The dashboard will be available at: `http://localhost:5000`

## Usage

1. **Pull Data**: Click the "Pull Data from CoinDesk API" button to fetch the latest Bitcoin price data and store it in the database
2. **View Data**: The dashboard automatically displays the latest 20 records
3. **View Statistics**: Statistics are displayed at the top showing total records, latest rate, average, min, and max rates
4. **Refresh**: Click "Refresh Data" to reload the data table

## SQL Practice Queries

Here are some example SQL queries you can practice with:

```sql
-- Get all records
SELECT * FROM bitcoin_prices;

-- Get latest 10 records
SELECT TOP 10 * FROM bitcoin_prices ORDER BY id DESC;

-- Calculate average USD rate
SELECT AVG(usd_rate_float) AS avg_usd_rate FROM bitcoin_prices;

-- Find records with USD rate above a certain value
SELECT * FROM bitcoin_prices WHERE usd_rate_float > 50000;

-- Get records by date range
SELECT * FROM bitcoin_prices 
WHERE time_updated_iso BETWEEN '2024-01-01' AND '2024-12-31';

-- Compare USD, GBP, and EUR rates
SELECT 
    time_updated_iso,
    usd_rate_float,
    gbp_rate_float,
    eur_rate_float,
    (usd_rate_float / gbp_rate_float) AS usd_to_gbp_ratio
FROM bitcoin_prices
ORDER BY id DESC;

-- Get statistics by currency
SELECT 
    AVG(usd_rate_float) AS avg_usd,
    AVG(gbp_rate_float) AS avg_gbp,
    AVG(eur_rate_float) AS avg_eur,
    MIN(usd_rate_float) AS min_usd,
    MAX(usd_rate_float) AS max_usd
FROM bitcoin_prices;

-- Count records per day
SELECT 
    CAST(time_updated_iso AS DATE) AS date,
    COUNT(*) AS record_count
FROM bitcoin_prices
GROUP BY CAST(time_updated_iso AS DATE)
ORDER BY date DESC;
```

## API Endpoints

- `GET /` - Main dashboard page
- `POST /api/pull-data` - Pull data from CoinDesk API and insert into database
- `GET /api/get-data?limit=20` - Get data from database (default limit: 10)
- `GET /api/stats` - Get statistics from database

## Technologies Used

- **Backend**: Python Flask
- **Database**: SQL Server
- **API**: CoinDesk Bitcoin Price API
- **Frontend**: HTML, CSS, JavaScript
- **Database Driver**: pyodbc

## Troubleshooting

### Connection Issues
- Verify SQL Server is running
- Check server name and database name in `app.py`
- Ensure Windows Authentication is enabled or update connection string
- Verify ODBC driver is installed

### API Issues
- Check internet connection
- Verify CoinDesk API is accessible: https://api.coindesk.com/v1/bpi/currentprice.json

## License

This project is for educational purposes.

