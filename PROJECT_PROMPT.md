# CoinDesk Bitcoin Price Dashboard - Project Prompt

## Project Overview

Build a Python-based web dashboard application that fetches real-time Bitcoin price data from the CoinDesk API and stores it in a SQL Server database. The application should provide an interactive dashboard with a button to pull data from the API and store it in the database. The main database table should contain 12-20 columns of data for SQL practice purposes.

## Technical Requirements

### Backend
- **Framework**: Python Flask (simple tech stack)
- **Database**: SQL Server (Microsoft SQL Server)
- **Database Connection**: Use pyodbc for SQL Server connectivity
- **API Integration**: CoinDesk Bitcoin Price API (https://api.coindesk.com/v1/bpi/currentprice.json)
- **Authentication**: Windows Authentication for SQL Server

### Frontend
- **Technology**: Simple HTML, CSS, and JavaScript
- **UI Requirements**:
  - Modern, responsive dashboard design
  - Statistics cards showing key metrics
  - Button to pull data from CoinDesk API
  - Data table displaying recent records
  - Refresh functionality

### Database Structure
- **Database Name**: CoinDeskDB
- **Main Table**: bitcoin_prices
- **Columns**: 20+ columns including:
  - Primary key (auto-increment ID)
  - Timestamps (record insertion time, API update times)
  - Chart information (chart name, disclaimer)
  - USD currency data (code, symbol, rate as string, rate as float, description)
  - GBP currency data (code, symbol, rate as string, rate as float, description)
  - EUR currency data (code, symbol, rate as string, rate as float, description)
- **Indexes**: Create indexes on timestamp and rate columns for better query performance

## Functional Requirements

1. **Database Setup**
   - Provide SQL script to create database and table
   - Include proper data types for all columns
   - Add indexes for performance optimization

2. **Data Fetching**
   - Fetch Bitcoin price data from CoinDesk API
   - Parse JSON response and extract all relevant fields
   - Handle API errors gracefully

3. **Data Storage**
   - Insert fetched data into SQL Server database
   - Store all 20+ columns of data
   - Handle database connection errors
   - Provide success/failure feedback

4. **Dashboard Features**
   - Display statistics: total records, latest rate, average rate, min rate, max rate
   - Show recent data records in a table format
   - "Pull Data" button to fetch and store new data
   - "Refresh Data" button to reload the data table
   - Real-time updates after data pull

5. **API Endpoints**
   - `GET /` - Main dashboard page
   - `POST /api/pull-data` - Fetch data from CoinDesk API and insert into database
   - `GET /api/get-data?limit=20` - Retrieve data from database
   - `GET /api/stats` - Get database statistics

## Data Source

**CoinDesk API Endpoint**: https://api.coindesk.com/v1/bpi/currentprice.json

**API Response Structure**:
```json
{
  "time": {
    "updated": "Oct 15, 2024 12:00:00 UTC",
    "updatedISO": "2024-10-15T12:00:00+00:00",
    "updateduk": "Oct 15, 2024 at 12:00 BST"
  },
  "disclaimer": "...",
  "chartName": "Bitcoin",
  "bpi": {
    "USD": {
      "code": "USD",
      "symbol": "&#36;",
      "rate": "45,123.4567",
      "description": "United States Dollar",
      "rate_float": 45123.4567
    },
    "GBP": { ... },
    "EUR": { ... }
  }
}
```

## Project Structure

```
SQL Coindesk/
├── app.py                  # Flask application with routes and API endpoints
├── database_setup.sql      # SQL script to create database and table
├── test_connection.py      # Database connection test script
├── requirements.txt        # Python dependencies
├── README.md              # Setup and usage instructions
├── PROJECT_PROMPT.md      # This file - project description
└── templates/
    └── dashboard.html     # Dashboard UI (HTML, CSS, JavaScript)
```

## Key Features

1. **One-Click Data Pull**: Simple button interface to fetch and store data
2. **Real-Time Statistics**: Live metrics from the database
3. **Data Visualization**: Table view of all stored records
4. **SQL Practice Ready**: 20+ columns with various data types for SQL query practice
5. **Error Handling**: Graceful error handling for API and database operations
6. **Connection Testing**: Utility script to verify database connectivity

## Use Cases

1. **SQL Learning**: Practice SQL queries on real-time cryptocurrency data
2. **Data Collection**: Build a historical database of Bitcoin prices
3. **Dashboard Monitoring**: Monitor Bitcoin price trends
4. **API Integration Practice**: Learn API integration with Python
5. **Database Management**: Practice database operations and queries

## Example SQL Practice Queries

- Calculate average Bitcoin price
- Find price trends over time
- Compare USD, GBP, and EUR rates
- Filter records by date range
- Aggregate statistics (min, max, average)
- Group by time periods
- Join operations (if multiple tables added later)

## Technical Stack Summary

- **Backend**: Python 3.8+, Flask
- **Database**: Microsoft SQL Server
- **Database Driver**: pyodbc
- **API**: CoinDesk REST API
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **Deployment**: Local development server

## Success Criteria

✅ Database connection established and tested  
✅ Table created with 20+ columns  
✅ API data successfully fetched and parsed  
✅ Data inserted into database correctly  
✅ Dashboard displays statistics and data  
✅ Button successfully pulls and stores new data  
✅ All 20 columns populated with API data  
✅ Ready for SQL query practice  

## Future Enhancements (Optional)

- Add data visualization charts (price trends over time)
- Implement scheduled automatic data pulls
- Add filtering and search functionality
- Export data to CSV/Excel
- Add more cryptocurrency data sources
- Implement user authentication
- Add data validation and cleaning
- Create SQL query builder interface

