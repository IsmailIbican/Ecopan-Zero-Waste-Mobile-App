from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.inventory import InventoryItem
from app.schemas.inventory import InventoryItemCreate, InventoryItemResponse, InventoryItemUpdate, InventoryItemScan
from app.services.barcode_service import get_product_name_from_api
import httpx
from datetime import date, timedelta

router = APIRouter()

# Adding a new item route (POST)

@router.post("/add", response_model = InventoryItemResponse)

def add_item(item : InventoryItemCreate, db: Session = Depends(get_db)) : 

    # Turning the first validated JSON data, into a database model ; 

    db_item = InventoryItem(
        name = item.name,
        barcode = item.barcode,
        quantity = item.quantity,
        unit = item.unit,
        expiration_date = item.expiration_date,
        image_url = item.image_url
    )

    # Adding to database and saving it 

    db.add(db_item)
    db.commit()

    # Then refresh the get ID that database automatically assigned : 

    db.refresh(db_item)

    return db_item

# Getting item as a list and will start when the data will come in /api/inventory.py

@router.get("/", response_model = list[InventoryItemResponse]) 

def get_items(skip : int = 0, limit : int = 100, db: Session = Depends(get_db)) : 
    
    items = db.query(InventoryItem).offset(skip).limit(limit).all()
    return items


# Updating Items : 

@router.put("/{item_id}", response_model = InventoryItemResponse ) 

def update_items(item_id : int, item_update : InventoryItemUpdate, db: Session = Depends(get_db)) : 


    # First is the find the item that we want to update
    item = db.query(InventoryItem).filter(InventoryItem.id == item_id).first()

    if not item : 
        raise HTTPException(status_code = 404, detail = "Error! : There is not item that can be updated!")
    
    # Just get the full data came from user
    update_data = item_update.model_dump(exclude_unset = True)

    for key, value in update_data.items() : 
        setattr(item, key, value)

    

    db.commit()
    db.refresh(item)

    return item


@router.delete("/{item_id}")

def delete_item(item_id : int, db: Session = Depends(get_db)):

    item = db.query(InventoryItem).filter(InventoryItem.id == item_id).first()

    if not item : 
        raise HTTPException(status_code= 404, detail = "There is no product has been found that you want to delete!")
    
    db.delete(item)
    db.commit()

    return {"Product has been deleted successfully"}

@router.post("/scan", response_model = InventoryItemResponse) 

# If we make scanning operation sync it will freeze the server till the get response so that we changed it as asycn to prevent freezing

async def scan_and_add_item(item : InventoryItemScan, db : Session = Depends(get_db)) : 

    product_data = await get_product_name_from_api(item.barcode)

    if not product_data : 
        product_name = "Unknown Product!"
        image_url = None
    else : 
        product_name = product_data["name"]
        image_url = product_data["image_url"]

    # Create a database model ; date and barcode will come from Flutter
    db_item = InventoryItem(
        name = product_name,
        barcode = item.barcode,
        expiration_date = item.expiration_date,
        image_url = item.image_url
    )

    # Save item to PostgreSQL
    db.add(db_item)
    db.commit()
    db.refresh(db_item)


    #Retrun value to Flutter
    return db_item

# Risk Module : 

@router.get("/risk", response_model= list[InventoryItemResponse])

def get_at_risk_items(days_warning : int = 3, db : Session = Depends(get_db)) : 

    """ 
    We set the `days_warning` variable to 3 to notify users about products with 3 days remaining until their expiration date.
    """

    today = date.today()

    # We declared target_date as today + 3 days as a cap.
    target_date = today + timedelta(days=days_warning)

    # We take all inventory item's expiration date which is equal or less than the target_date
    risk_items = db.query(InventoryItem).filter(InventoryItem.expiration_date <= target_date).all()

    return risk_items