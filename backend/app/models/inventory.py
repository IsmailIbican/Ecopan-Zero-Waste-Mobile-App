from sqlalchemy import Column, Integer, String, Date, Float
from app.core.database import Base

class InventoryItem(Base) : 

    __tablename__ = "inventory_items" # Creating a table name for docker container that we created (Just a table name)

    # Declaring Columns : 

    id = Column(Integer, primary_key = True, index = True)
    name = Column(String, index= True)
    barcode = Column(String, unique = True, index = True, nullable = True)
    expiration_date = Column(Date)
    image_url = Column(String, nullable = True)
    quantity = Column(Float, nullable = False, default = 1.0)
    unit = Column(String, nullable = False, default = 'Adet')

    