"""
Database Connection Test Script
This script tests the connection to SQL Server and verifies the database setup.
"""

import pyodbc
import sys

# SQL Server Connection Configuration
SERVER = 'SUMANTH\\SQLEXPRESS'
DATABASE = 'CoinDeskDB'
DRIVER = '{ODBC Driver 17 for SQL Server}'  # Try common drivers

def test_connection():
    """Test database connection"""
    print("=" * 60)
    print("SQL Server Connection Test")
    print("=" * 60)
    print(f"Server: {SERVER}")
    print(f"Database: {DATABASE}")
    print(f"Driver: {DRIVER}")
    print("-" * 60)
    
    # Try to connect
    try:
        print("\n1. Testing connection...")
        conn_str = (
            f'DRIVER={DRIVER};'
            f'SERVER={SERVER};'
            f'DATABASE={DATABASE};'
            f'Trusted_Connection=yes;'
        )
        
        conn = pyodbc.connect(conn_str, timeout=5)
        print("   [OK] Connection successful!")
        
        # Test query
        print("\n2. Testing database query...")
        cursor = conn.cursor()
        cursor.execute("SELECT @@VERSION AS SQLServerVersion")
        version = cursor.fetchone()[0]
        print(f"   [OK] Query successful!")
        print(f"   SQL Server Version: {version[:50]}...")
        
        # Check if table exists
        print("\n3. Checking if bitcoin_prices table exists...")
        cursor.execute("""
            SELECT COUNT(*) 
            FROM INFORMATION_SCHEMA.TABLES 
            WHERE TABLE_NAME = 'bitcoin_prices'
        """)
        table_exists = cursor.fetchone()[0]
        
        if table_exists:
            print("   [OK] Table 'bitcoin_prices' exists!")
            
            # Get record count
            cursor.execute("SELECT COUNT(*) FROM bitcoin_prices")
            count = cursor.fetchone()[0]
            print(f"   Current records in table: {count}")
            
            # Get table structure
            print("\n4. Table structure:")
            cursor.execute("""
                SELECT COLUMN_NAME, DATA_TYPE, CHARACTER_MAXIMUM_LENGTH, IS_NULLABLE
                FROM INFORMATION_SCHEMA.COLUMNS
                WHERE TABLE_NAME = 'bitcoin_prices'
                ORDER BY ORDINAL_POSITION
            """)
            columns = cursor.fetchall()
            print(f"   Total columns: {len(columns)}")
            for col in columns[:5]:  # Show first 5 columns
                print(f"   - {col[0]} ({col[1]})")
            if len(columns) > 5:
                print(f"   ... and {len(columns) - 5} more columns")
        else:
            print("   [WARNING] Table 'bitcoin_prices' does not exist!")
            print("   [TIP] Please run database_setup.sql to create the table.")
        
        cursor.close()
        conn.close()
        
        print("\n" + "=" * 60)
        print("[SUCCESS] All tests passed! Database connection is working.")
        print("=" * 60)
        return True
        
    except pyodbc.Error as e:
        print(f"\n[ERROR] Connection failed!")
        print(f"Error: {str(e)}")
        print("\nTroubleshooting steps:")
        print("1. Verify SQL Server is running")
        print("2. Check server name: " + SERVER)
        print("3. Verify database exists: " + DATABASE)
        print("4. Check ODBC driver installation")
        print("\nTrying alternative drivers...")
        
        # Try alternative drivers
        alternative_drivers = [
            '{ODBC Driver 13 for SQL Server}',
            '{SQL Server}',
            '{SQL Server Native Client 11.0}',
            '{ODBC Driver 18 for SQL Server}'
        ]
        
        for alt_driver in alternative_drivers:
            try:
                print(f"\n   Trying driver: {alt_driver}")
                conn_str = (
                    f'DRIVER={alt_driver};'
                    f'SERVER={SERVER};'
                    f'DATABASE={DATABASE};'
                    f'Trusted_Connection=yes;'
                )
                test_conn = pyodbc.connect(conn_str, timeout=5)
                print(f"   [OK] Success with driver: {alt_driver}")
                print(f"\n   [TIP] Update app.py with: DRIVER = '{alt_driver}'")
                test_conn.close()
                return True
            except:
                print(f"   [FAILED] Could not connect with driver: {alt_driver}")
                continue
        
        print("\n" + "=" * 60)
        print("[ERROR] Could not establish connection with any driver.")
        print("=" * 60)
        return False
        
    except Exception as e:
        print(f"\n[ERROR] Unexpected error: {str(e)}")
        print("\n" + "=" * 60)
        return False

def list_available_drivers():
    """List all available ODBC drivers"""
    print("\n" + "=" * 60)
    print("Available ODBC Drivers:")
    print("=" * 60)
    drivers = pyodbc.drivers()
    if drivers:
        for driver in drivers:
            if 'SQL Server' in driver:
                print(f"  [OK] {driver}")
    else:
        print("  No SQL Server drivers found!")
    print("=" * 60)

if __name__ == '__main__':
    print("\n")
    list_available_drivers()
    print("\n")
    success = test_connection()
    sys.exit(0 if success else 1)

