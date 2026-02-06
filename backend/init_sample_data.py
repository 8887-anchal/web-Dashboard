"""
Sample data initialization script for MongoDB
Run this script to populate the database with sample data
"""

from pymongo import MongoClient
from datetime import datetime, timedelta
import os
from dotenv import load_dotenv

load_dotenv()

MONGODB_URL = os.getenv("MONGODB_URL", "mongodb://localhost:27017")
DATABASE_NAME = os.getenv("DATABASE_NAME", "dashboard_db")

def init_sample_data():
    """Initialize sample data in MongoDB"""
    client = MongoClient(MONGODB_URL)
    db = client[DATABASE_NAME]
    
    # Clear existing data
    db["sales"].delete_many({})
    db["analytics"].delete_many({})
    db["inventory"].delete_many({})
    
    # Sample Sales Data
    sales_data = [
        {
            "month": "January",
            "revenue": 45000,
            "units_sold": 1200,
            "customer_count": 420,
            "timestamp": datetime.now() - timedelta(days=30)
        },
        {
            "month": "February",
            "revenue": 52000,
            "units_sold": 1450,
            "customer_count": 480,
            "timestamp": datetime.now() - timedelta(days=20)
        },
        {
            "month": "March",
            "revenue": 58000,
            "units_sold": 1650,
            "customer_count": 520,
            "timestamp": datetime.now() - timedelta(days=10)
        },
        {
            "month": "April",
            "revenue": 62000,
            "units_sold": 1750,
            "customer_count": 550,
            "timestamp": datetime.now()
        },
    ]
    
    # Sample Analytics Data
    analytics_data = [
        {
            "metric_name": "user_engagement",
            "value": 85.5,
            "date": "2024-01-15",
            "category": "user_activity",
            "timestamp": datetime.now() - timedelta(days=8)
        },
        {
            "metric_name": "conversion_rate",
            "value": 3.2,
            "date": "2024-01-16",
            "category": "sales",
            "timestamp": datetime.now() - timedelta(days=7)
        },
        {
            "metric_name": "bounce_rate",
            "value": 42.1,
            "date": "2024-01-17",
            "category": "website",
            "timestamp": datetime.now() - timedelta(days=6)
        },
        {
            "metric_name": "customer_satisfaction",
            "value": 4.7,
            "date": "2024-01-18",
            "category": "feedback",
            "timestamp": datetime.now() - timedelta(days=5)
        },
    ]
    
    # Sample Inventory Data
    inventory_data = [
        {
            "product_name": "Widget A",
            "quantity": 500,
            "warehouse_location": "Warehouse-East",
            "last_updated": datetime.now() - timedelta(days=2),
            "timestamp": datetime.now()
        },
        {
            "product_name": "Gadget B",
            "quantity": 350,
            "warehouse_location": "Warehouse-West",
            "last_updated": datetime.now() - timedelta(days=1),
            "timestamp": datetime.now()
        },
        {
            "product_name": "Device C",
            "quantity": 200,
            "warehouse_location": "Warehouse-Central",
            "last_updated": datetime.now(),
            "timestamp": datetime.now()
        },
        {
            "product_name": "Component D",
            "quantity": 1200,
            "warehouse_location": "Warehouse-East",
            "last_updated": datetime.now(),
            "timestamp": datetime.now()
        },
    ]
    
    # Insert data
    sales_result = db["sales"].insert_many(sales_data)
    analytics_result = db["analytics"].insert_many(analytics_data)
    inventory_result = db["inventory"].insert_many(inventory_data)
    
    print(f"✓ Inserted {len(sales_result.inserted_ids)} sales records")
    print(f"✓ Inserted {len(analytics_result.inserted_ids)} analytics records")
    print(f"✓ Inserted {len(inventory_result.inserted_ids)} inventory records")
    
    # Verify data
    sales_count = db["sales"].count_documents({})
    analytics_count = db["analytics"].count_documents({})
    inventory_count = db["inventory"].count_documents({})
    
    print(f"\n📊 Database Summary:")
    print(f"   Sales Records: {sales_count}")
    print(f"   Analytics Records: {analytics_count}")
    print(f"   Inventory Records: {inventory_count}")
    
    client.close()
    print("\n✅ Sample data initialization complete!")

if __name__ == "__main__":
    try:
        init_sample_data()
    except Exception as e:
        print(f"❌ Error initializing sample data: {e}")
