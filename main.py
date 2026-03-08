from fastapi import FastAPI
from typing import Optional

from pydantic import BaseModel
import asyncio

class Item(BaseModel):
    name: str
    price: float
    is_offer: bool = False


app = FastAPI()


fake_db = {
    1: {"name": "keyboard", "price": 299},
    2: {"name": "mouse", "price": 99},
}

@app.get("/")
def home():
    return {"message": "my first fast api web is online!"}

@app.get("/items/{item_id}")
def get_item(item_id: int):
    return fake_db.get(item_id, {"error": "cannot find item"})

@app.get("/search")
def search_item(name: str, limit: Optional[int] = 10):
    return {"searching_for": name, "limit": limit}

@app.post("/items/")
def create_item(item: Item):
    new_id = len(fake_db) + 1
    fake_db[new_id] = {"name": item.name, "price": item.price}

    return {
        "message": "item created",
        "item_id": new_id,
        "data": item
    }

@app.get("/slow-data")
async def get_slow_data():
    await asyncio.sleep(3)
    return {"message": "3 sec passed and this is async"}
