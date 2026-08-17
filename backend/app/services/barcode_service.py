import httpx
from typing import Optional, Dict

async def get_product_name_from_api(barcode:str) -> Optional[Dict[str, str]]:

    """Will take barcode number from the user camera then it will check the barcode number on OpenFoodFacts API
    If product is exists, it will return dict, if does not exist will return None 
    """
    
    url = f"https://world.openfoodfacts.org/api/v0/product/{barcode}.json" # Free barcode checker open web site for all developers

    try : 

        async with httpx.AsyncClient() as client : 

            response = await client.get(url)

            if response.status_code == 200 : 
                data = response.json()

                if data.get('status') == 1 : 
                    product_info = data.get("product", {})
                    product_name = product_info.get("product_name", "Unknown Product!")
                    
                    image_url = product_info.get("image_front_url")
                    if not image_url or image_url == "":
                        image_url = None

                    return {"name" : product_name, "image_url" : image_url}
                
        return None
    
    except Exception as e : 
        print(f"API has shutted down : {e}")
        return None