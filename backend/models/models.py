from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional
from bson import ObjectId

class PyObjectId(str):
    @classmethod
    def __get_validators__(cls):
        yield cls.validate

    @classmethod
    def validate(cls, v):
        if not ObjectId.is_valid(v):
            raise ValueError("Invalid ObjectId")
        return ObjectId(v)

    def __repr__(self):
        return f"ObjectId('{self}')"

class SalesData(BaseModel):
    id: Optional[PyObjectId] = Field(alias="_id")
    month: str
    revenue: float
    units_sold: int
    customer_count: int
    timestamp: datetime = Field(default_factory=datetime.now)

    class Config:
        arbitrary_types_allowed = True
        populate_by_name = True

class AnalyticsData(BaseModel):
    id: Optional[PyObjectId] = Field(alias="_id")
    metric_name: str
    value: float
    date: str
    category: str
    timestamp: datetime = Field(default_factory=datetime.now)

    class Config:
        arbitrary_types_allowed = True
        populate_by_name = True

class InventoryData(BaseModel):
    id: Optional[PyObjectId] = Field(alias="_id")
    product_name: str
    quantity: int
    warehouse_location: str
    last_updated: datetime = Field(default_factory=datetime.now)
    timestamp: datetime = Field(default_factory=datetime.now)

    class Config:
        arbitrary_types_allowed = True
        populate_by_name = True
