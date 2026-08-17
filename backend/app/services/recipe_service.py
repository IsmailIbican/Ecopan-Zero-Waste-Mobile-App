import os
from google import genai
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

async def get_chat_response_from_gemini(ingredients: list[str], user_message: str) -> str: 
    try: 
        system_prompt = "Sen yaratıcı, esprili ve profesyonel bir Türk şefsin (Şef Gemini). Kullanıcının dolabındaki taze malzemeleri biliyorsun. Kullanıcıyla sohbet et, onun isteklerine göre pratik, israfı önleyen tarifler ver veya mutfakla ilgili sorularını yanıtla. Çok uzun destanlar yazma, samimi ve net ol."
        

        fridge_context = f"Dolaptaki Malzemeler: {', '.join(ingredients) if ingredients else 'Dolapta hiç taze ürün kalmamış.'}"
        

        full_prompt = f"{system_prompt}\n\n{fridge_context}\n\nKullanıcı Mesajı: {user_message}"


        response = client.models.generate_content(
            model='gemini-1.5-flash-8b',
            contents=full_prompt
        )

        return response.text
    
    except Exception as e: 
        print(f"Gemini error: {e}")
        return "Şef Gemini şu an mutfakta çok yoğun, lütfen birazdan tekrar dene!"