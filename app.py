from flask import Flask, render_template, jsonify, request
import pyodbc
import requests
from datetime import datetime
import json

app = Flask(__name__)

# SQL Server Connection Configuration
SERVER = 'SUMANTH\\SQLEXPRESS'
DATABASE = 'CoinDeskDB'
DRIVER = '{ODBC Driver 17 for SQL Server}'  # Adjust based on your installed driver

def get_db_connection():
    """Create and return database connection"""
    try:
        conn = pyodbc.connect(
            f'DRIVER={DRIVER};'
            f'SERVER={SERVER};'
            f'DATABASE={DATABASE};'
            f'Trusted_Connection=yes;'
        )
        return conn
    except Exception as e:
        print(f"Database connection error: {e}")
        return None

def fetch_coindesk_data():
    """Fetch data from CoinDesk API"""
    try:
        url = 'https://api.coindesk.com/v1/bpi/currentprice.json'
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        return data
    except Exception as e:
        print(f"API fetch error: {e}")
        return None

def parse_and_insert_data(api_data):
    """Parse API data and insert into SQL Server"""
    if not api_data:
        return False, "No data received from API"
    
    try:
        # Extract data from API response
        time_data = api_data.get('time', {})
        bpi = api_data.get('bpi', {})
        
        usd = bpi.get('USD', {})
        gbp = bpi.get('GBP', {})
        eur = bpi.get('EUR', {})
        
        # Parse ISO datetime
        time_updated_iso = None
        if time_data.get('updatedISO'):
            try:
                time_updated_iso = datetime.fromisoformat(time_data['updatedISO'].replace('Z', '+00:00'))
            except:
                pass
        
        # Prepare data tuple (20 columns)
        record = (
            time_data.get('updated', ''),
            time_updated_iso,
            time_data.get('updateduk', ''),
            api_data.get('chartName', ''),
            api_data.get('disclaimer', ''),
            usd.get('code', ''),
            usd.get('symbol', ''),
            usd.get('rate', ''),
            float(usd.get('rate_float', 0)),
            usd.get('description', ''),
            gbp.get('code', ''),
            gbp.get('symbol', ''),
            gbp.get('rate', ''),
            float(gbp.get('rate_float', 0)),
            gbp.get('description', ''),
            eur.get('code', ''),
            eur.get('symbol', ''),
            eur.get('rate', ''),
            float(eur.get('rate_float', 0)),
            eur.get('description', '')
        )
        
        # Insert into database
        conn = get_db_connection()
        if not conn:
            return False, "Database connection failed"
        
        cursor = conn.cursor()
        insert_query = """
        INSERT INTO bitcoin_prices (
            time_updated, time_updated_iso, time_updated_uk, chart_name, disclaimer,
            usd_code, usd_symbol, usd_rate, usd_rate_float, usd_description,
            gbp_code, gbp_symbol, gbp_rate, gbp_rate_float, gbp_description,
            eur_code, eur_symbol, eur_rate, eur_rate_float, eur_description
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """
        
        cursor.execute(insert_query, record)
        conn.commit()
        
        cursor.close()
        conn.close()
        
        return True, "Data inserted successfully"
        
    except Exception as e:
        return False, f"Error inserting data: {str(e)}"

@app.route('/')
def index():
    """Render the main dashboard"""
    return render_template('dashboard.html')

@app.route('/api/pull-data', methods=['POST'])
def pull_data():
    """API endpoint to pull data from CoinDesk and insert into database"""
    try:
        # Fetch data from CoinDesk API
        api_data = fetch_coindesk_data()
        
        if not api_data:
            return jsonify({
                'success': False,
                'message': 'Failed to fetch data from CoinDesk API'
            }), 500
        
        # Insert data into database
        success, message = parse_and_insert_data(api_data)
        
        if success:
            return jsonify({
                'success': True,
                'message': message,
                'data': {
                    'usd_rate': api_data.get('bpi', {}).get('USD', {}).get('rate', 'N/A'),
                    'timestamp': api_data.get('time', {}).get('updated', 'N/A')
                }
            })
        else:
            return jsonify({
                'success': False,
                'message': message
            }), 500
            
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Error: {str(e)}'
        }), 500

@app.route('/api/get-data', methods=['GET'])
def get_data():
    """API endpoint to retrieve data from database"""
    try:
        conn = get_db_connection()
        if not conn:
            return jsonify({
                'success': False,
                'message': 'Database connection failed'
            }), 500
        
        limit = request.args.get('limit', 10, type=int)
        
        cursor = conn.cursor()
        query = f"""
        SELECT TOP {limit}
            id, record_timestamp, time_updated, time_updated_iso, time_updated_uk,
            chart_name, usd_code, usd_symbol, usd_rate, usd_rate_float, usd_description,
            gbp_code, gbp_symbol, gbp_rate, gbp_rate_float, gbp_description,
            eur_code, eur_symbol, eur_rate, eur_rate_float, eur_description
        FROM bitcoin_prices
        ORDER BY id DESC
        """
        
        cursor.execute(query)
        columns = [column[0] for column in cursor.description]
        rows = cursor.fetchall()
        
        data = []
        for row in rows:
            row_dict = {}
            for i, col in enumerate(columns):
                value = row[i]
                if isinstance(value, datetime):
                    value = value.isoformat()
                row_dict[col] = value
            data.append(row_dict)
        
        cursor.close()
        conn.close()
        
        return jsonify({
            'success': True,
            'data': data,
            'count': len(data)
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Error: {str(e)}'
        }), 500

@app.route('/api/stats', methods=['GET'])
def get_stats():
    """API endpoint to get statistics from database"""
    try:
        conn = get_db_connection()
        if not conn:
            return jsonify({
                'success': False,
                'message': 'Database connection failed'
            }), 500
        
        cursor = conn.cursor()
        
        # Get total records
        cursor.execute("SELECT COUNT(*) FROM bitcoin_prices")
        total_records = cursor.fetchone()[0]
        
        # Get latest USD rate
        cursor.execute("SELECT TOP 1 usd_rate_float FROM bitcoin_prices ORDER BY id DESC")
        latest_rate = cursor.fetchone()
        latest_rate = latest_rate[0] if latest_rate else None
        
        # Get average USD rate
        cursor.execute("SELECT AVG(usd_rate_float) FROM bitcoin_prices")
        avg_rate = cursor.fetchone()[0]
        
        # Get min and max rates
        cursor.execute("SELECT MIN(usd_rate_float), MAX(usd_rate_float) FROM bitcoin_prices")
        min_max = cursor.fetchone()
        
        cursor.close()
        conn.close()
        
        return jsonify({
            'success': True,
            'stats': {
                'total_records': total_records,
                'latest_usd_rate': latest_rate,
                'average_usd_rate': round(avg_rate, 2) if avg_rate else None,
                'min_usd_rate': min_max[0] if min_max[0] else None,
                'max_usd_rate': min_max[1] if min_max[1] else None
            }
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Error: {str(e)}'
        }), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)

