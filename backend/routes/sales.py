from fastapi import APIRouter, HTTPException, Query
from datetime import datetime, timedelta
from main import db
from models.models import SalesData
from typing import List

router = APIRouter()


def _stringify_id(doc: dict) -> dict:
    if isinstance(doc, dict) and "_id" in doc:
        doc["_id"] = str(doc["_id"])
    return doc

@router.get("/")
async def get_sales_data():
    """Get all sales data"""
    try:
        sales = await db["sales"].find({}).to_list(length=100)
        sales = [_stringify_id(d) for d in sales]
        return {"data": sales, "count": len(sales)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/monthly")
async def get_monthly_sales(months: int = Query(12, ge=1, le=60)):
    """Get monthly sales aggregation"""
    try:
        pipeline = [
            {
                "$group": {
                    "_id": "$month",
                    "total_revenue": {"$sum": "$revenue"},
                    "total_units": {"$sum": "$units_sold"},
                    "avg_customers": {"$avg": "$customer_count"}
                }
            },
            {"$sort": {"_id": 1}},
            {"$limit": months}
        ]
        
        sales = db["sales"].aggregate(pipeline)
        result = await sales.to_list(length=months)
        return {"data": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/trend")
async def get_sales_trend(days: int = Query(30, ge=1, le=365)):
    """Get sales trend for the last N days"""
    try:
        start_date = datetime.now() - timedelta(days=days)
        pipeline = [
            {
                "$match": {
                    "timestamp": {"$gte": start_date}
                }
            },
            {
                "$group": {
                    "_id": {"$dateToString": {"format": "%Y-%m-%d", "date": "$timestamp"}},
                    "revenue": {"$sum": "$revenue"},
                    "units": {"$sum": "$units_sold"}
                }
            },
            {"$sort": {"_id": 1}}
        ]
        
        sales = db["sales"].aggregate(pipeline)
        result = await sales.to_list(length=None)
        return {"data": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/")
async def create_sales_record(sales_data: SalesData):
    """Create a new sales record"""
    try:
        result = await db["sales"].insert_one(sales_data.dict(exclude_unset=True))
        return {"id": str(result.inserted_id), "status": "created"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/summary")
async def get_sales_summary():
    """Get sales summary statistics"""
    try:
        pipeline = [
            {
                "$group": {
                    "_id": None,
                    "total_revenue": {"$sum": "$revenue"},
                    "total_units": {"$sum": "$units_sold"},
                    "avg_revenue": {"$avg": "$revenue"},
                    "max_revenue": {"$max": "$revenue"},
                    "min_revenue": {"$min": "$revenue"},
                    "record_count": {"$sum": 1}
                }
            }
        ]
        
        sales = db["sales"].aggregate(pipeline)
        result = await sales.to_list(length=1)
        return {"summary": result[0] if result else {}}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
