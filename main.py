from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional, List

app = FastAPI()

# Модель данных
class Item(BaseModel):
    id: int
    name: str
    description: Optional[str] = None
    price: float
    tax: Optional[float] = 0.0

# "База данных"
items_db: List[Item] = []

# GET /items/ – возвращает список всех элементов
@app.get("/items/", response_model=List[Item])
def get_items():
    return items_db

# GET /items/{item_id} – возвращает один элемент по ID
@app.get("/items/{item_id}", response_model=Item)
def get_item(item_id: int):
    for item in items_db:
        if item.id == item_id:
            return item
    raise HTTPException(status_code=404, detail="Item not found")

# POST /items/ – принимает новый элемент и добавляет его в "базу данных"
@app.post("/items/", status_code=201)
def create_item(item: Item):
    # Проверка на дубликат ID
    for existing_item in items_db:
        if existing_item.id == item.id:
            raise HTTPException(status_code=400, detail="Item with this ID already exists")
    
    items_db.append(item)
    return {"message": f"Item {item.name} added", "item": item}

# PUT /items/{item_id} – обновляет существующий элемент
@app.put("/items/{item_id}", response_model=Item)
def update_item(item_id: int, updated_item: Item):
    for index, item in enumerate(items_db):
        if item.id == item_id:
            items_db[index] = updated_item
            return updated_item
    raise HTTPException(status_code=404, detail="Item not found")

# DELETE /items/{item_id} – удаляет элемент по ID
@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    for index, item in enumerate(items_db):
        if item.id == item_id:
            deleted_item = items_db.pop(index)
            return {"message": f"Item {deleted_item.name} deleted"}
    raise HTTPException(status_code=404, detail="Item not found")