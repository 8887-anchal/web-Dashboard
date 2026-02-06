from fastapi import APIRouter, HTTPException
from main import db
from models.models import InventoryData

router = APIRouter()


def _stringify_id(doc: dict) -> dict:
    if isinstance(doc, dict) and "_id" in doc:
        doc["_id"] = str(doc["_id"])
    return doc

@router.get("/")
async def get_inventory_data():
    """Get all inventory data"""
    try:
        inventory = await db["inventory"].find({}).to_list(length=100)
        inventory = [_stringify_id(d) for d in inventory]
        return {"data": inventory, "count": len(inventory)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/by-location/{warehouse}")
async def get_inventory_by_location(warehouse: str):
    """Get inventory data for a specific warehouse"""
    try:
        data = await db["inventory"].find({"warehouse_location": warehouse}).to_list(length=100)
        data = [_stringify_id(d) for d in data]
        return {"warehouse": warehouse, "data": data, "count": len(data)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/summary")
async def get_inventory_summary():
    """Get inventory summary statistics"""
    try:
        pipeline = [
            {
                "$group": {
                    "_id": "$warehouse_location",
                    "total_quantity": {"$sum": "$quantity"},
                    "product_count": {"$sum": 1},
                    "avg_quantity": {"$avg": "$quantity"}
                }
            },
            {"$sort": {"_id": 1}}
        ]
        
        inventory = db["inventory"].aggregate(pipeline)
        result = await inventory.to_list(length=None)
        return {"summary": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/low-stock")
async def get_low_stock_items(threshold: int = 50):
    """Get inventory items below a threshold"""
    try:
        data = await db["inventory"].find({"quantity": {"$lt": threshold}}).to_list(length=100)
        data = [_stringify_id(d) for d in data]
        return {"threshold": threshold, "data": data, "count": len(data)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/")
async def create_inventory_record(inventory_data: InventoryData):
    """Create a new inventory record"""
    try:
        result = await db["inventory"].insert_one(inventory_data.dict(exclude_unset=True))
        return {"id": str(result.inserted_id), "status": "created"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
