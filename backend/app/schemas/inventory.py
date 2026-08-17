from pydantic import BaseModel
from datetime import date
from typing import Optional

# The part that data comes from flutter we will use this filter instead of taking them as one

class InventoryItemCreate(BaseModel) :
    name : str
    quantity : float
    unit : str
    barcode: Optional[str] = None
    expiration_date : date
    image_url : Optional[str] = None


# The part that we sent the data to flutter 

class InventoryItemResponse(InventoryItemCreate) : 
    id : int

    class Config : 
        from_attributes = True # Turns sqlalchemy model to JSON 

# The schema that we use while we are updating items
class InventoryItemUpdate(BaseModel) : 
    name : Optional[str] = None
    quantity : Optional[float] = None
    unit : Optional[str] = None
    barcode : Optional[str] = None
    expiration_date : Optional[date] = None
    image_url : Optional[str] = None

class InventoryItemScan(BaseModel) : 
    barcode : str
    expiration_date : date
