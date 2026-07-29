from typing import Dict, Optional

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()


class Item(BaseModel):
    name: str
    description: Optional[str] = None
    price: float


items: Dict[int, Item] = {
    1: Item(name="Laptop", description="A portable computer", price=1299.99),
    2: Item(name="Headphones", description="Noise-cancelling headphones", price=199.99),
}


@app.get("/", tags=["Root"])
def read_root():
    return {"message": "Welcome to the FastAPI REST API"}


@app.get("/items/", response_model=list[Item], tags=["Items"])
def list_items():
    return list(items.values())


@app.get("/items/{item_id}", response_model=Item, tags=["Items"])
def get_item(item_id: int):
    if item_id not in items:
        raise HTTPException(status_code=404, detail="Item not found")
    return items[item_id]


@app.post("/items/", response_model=Item, tags=["Items"])
def create_item(item: Item):
    new_id = max(items.keys(), default=0) + 1
    items[new_id] = item
    return item


@app.put("/items/{item_id}", response_model=Item, tags=["Items"])
def update_item(item_id: int, item: Item):
    if item_id not in items:
        raise HTTPException(status_code=404, detail="Item not found")
    items[item_id] = item
    return item


@app.delete("/items/{item_id}", tags=["Items"])
def delete_item(item_id: int):
    if item_id not in items:
        raise HTTPException(status_code=404, detail="Item not found")
    del items[item_id]
    return {"detail": "Item deleted"}
