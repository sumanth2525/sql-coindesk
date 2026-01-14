-- CoinDesk Bitcoin Price Data Database Setup
-- Run this script in SQL Server Management Studio

-- Create Database
IF NOT EXISTS (SELECT * FROM sys.databases WHERE name = 'CoinDeskDB')
BEGIN
    CREATE DATABASE CoinDeskDB;
END
GO

USE CoinDeskDB;
GO

-- Create Main Table with 20 columns for SQL practice
IF OBJECT_ID('dbo.bitcoin_prices', 'U') IS NOT NULL
    DROP TABLE dbo.bitcoin_prices;
GO

CREATE TABLE bitcoin_prices (
    id INT IDENTITY(1,1) PRIMARY KEY,
    record_timestamp DATETIME DEFAULT GETDATE(),
    time_updated VARCHAR(100),
    time_updated_iso DATETIME,
    time_updated_uk VARCHAR(100),
    chart_name VARCHAR(50),
    disclaimer TEXT,
    usd_code VARCHAR(10),
    usd_symbol VARCHAR(10),
    usd_rate VARCHAR(50),
    usd_rate_float FLOAT,
    usd_description VARCHAR(255),
    gbp_code VARCHAR(10),
    gbp_symbol VARCHAR(10),
    gbp_rate VARCHAR(50),
    gbp_rate_float FLOAT,
    gbp_description VARCHAR(255),
    eur_code VARCHAR(10),
    eur_symbol VARCHAR(10),
    eur_rate VARCHAR(50),
    eur_rate_float FLOAT,
    eur_description VARCHAR(255)
);
GO

-- Create Index on timestamp for better query performance
CREATE INDEX IX_bitcoin_prices_time_updated_iso ON bitcoin_prices(time_updated_iso);
GO

-- Create Index on USD rate for filtering queries
CREATE INDEX IX_bitcoin_prices_usd_rate_float ON bitcoin_prices(usd_rate_float);
GO

PRINT 'Database and table created successfully!';
GO

