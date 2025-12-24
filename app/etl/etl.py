from app.db.db_connection import get_db_connection
import time
import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_URL = os.getenv("API_URL")
API_KEY = os.getenv("API_KEY")

def get_api_data():
    while True:
        print("Attempting to fetch API data...")
        try:
            response = requests.get(
                url=API_URL,
                params={'id': '1'},
                headers={
                    "X-CMC_PRO_API_KEY": API_KEY, 
                    "Accepts": "application/json"
                }
            )
            data = response.json()
            print("API data fetched successfully.")
            return data
        except requests.RequestException as e:
            print(f"API request failed: {e}")
            print("Retrying in 5 seconds...")
            time.sleep(5)
    
def etl_process():
    db_conn = get_db_connection()
    cursor = db_conn.cursor()

    while True:
        try:

            data = get_api_data()

            crypto = data['data']['1']['name']
            price = data['data']['1']['quote']['USD']['price']
            
            query = """
                    INSERT INTO crypto_prices (crypto, price_usd)
                    VALUES (%s, %s);
                    """
            cursor.execute(query, (crypto, price))
            db_conn.commit()
            print(f"Inserted data into database: {crypto} - ${price}")
        except Exception as e:
            print(f"Failed to insert data into database: {e}")
            db_conn.rollback()
        
        time.sleep(60)
