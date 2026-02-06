from fastapi import APIRouter, HTTPException, Query
from main import db
from models.models import AnalyticsData
from typing import List

router = APIRouter()


def _stringify_id(doc: dict) -> dict:
    if isinstance(doc, dict) and "_id" in doc:
        doc["_id"] = str(doc["_id"])
    return doc

@router.get("/")
async def get_analytics_data():
    """Get all analytics data"""
    try:
        analytics = await db["analytics"].find({}).to_list(length=100)
        analytics = [_stringify_id(d) for d in analytics]
        return {"data": analytics, "count": len(analytics)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/by-metric/{metric_name}")
async def get_analytics_by_metric(metric_name: str):
    """Get analytics data for a specific metric"""
    try:
        data = await db["analytics"].find({"metric_name": metric_name}).to_list(length=100)
        data = [_stringify_id(d) for d in data]
        return {"metric": metric_name, "data": data, "count": len(data)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/by-category/{category}")
async def get_analytics_by_category(category: str):
    """Get analytics data for a specific category"""
    try:
        data = await db["analytics"].find({"category": category}).to_list(length=100)
        data = [_stringify_id(d) for d in data]
        return {"category": category, "data": data, "count": len(data)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/dashboard")
async def get_analytics_dashboard():
    """Get comprehensive analytics dashboard data"""
    try:
        pipeline = [
            {
                "$group": {
                    "_id": "$metric_name",
                    "avg_value": {"$avg": "$value"},
                    "max_value": {"$max": "$value"},
                    "min_value": {"$min": "$value"},
                    "count": {"$sum": 1}
                }
            },
            {"$sort": {"_id": 1}}
        ]
        
        analytics = db["analytics"].aggregate(pipeline)
        result = await analytics.to_list(length=None)
        return {"metrics": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/")
async def create_analytics_record(analytics_data: AnalyticsData):
    """Create a new analytics record"""
    try:
        result = await db["analytics"].insert_one(analytics_data.dict(exclude_unset=True))
        return {"id": str(result.inserted_id), "status": "created"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
