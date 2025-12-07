from fastapi import FastAPI, HTTPException
from scraper import get_menu_details

app = FastAPI(title="DoorDash Menu API")

@app.get("/")
def home():
    return {"message": "API Working 🚀"}


@app.get("/scrape")
def scrape(url: str):
    if not url.startswith("https://www.doordash.com/store/"):
        raise HTTPException(status_code=400, detail="❌ Invalid URL format. DoorDash store URL required.")

    url = url.split("?")[0].split("#")[0]  # Clean URL

    result = get_menu_details(url)
    return result
# url="https://www.doordash.com/store/fresco-pizza-&-shawarma-san-francisco-25096354/"
# result = get_menu_details(url)
# print(result)