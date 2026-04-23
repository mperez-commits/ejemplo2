from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional

app = FastAPI()

# Definimos un modelo de datos
class Item(BaseModel):
    name: str
    description: Optional[str] = None
    price: float
    tax: Optional[float] = None

# CREATE - POST
@app.post("/items/")
async def create_item(item: Item): # Usamos el modelo Item en lugar de dict
    return {"message": "Item creado con éxito", "item": item}

# READ - GET
@app.get("/items/{item_id}")
async def read_item(item_id: int):
    return {"item_id": item_id, "status": "found"} 

# UPDATE - PUT
@app.put("/items/{item_id}")
async def update_item(item_id: int, item: Item): 
    return {"item_id": item_id, "updated_item": item}   

# DELETE - DELETE
@app.delete("/items/{item_id}")
async def delete_item(item_id: int):
    return {"item_id": item_id, "message": "Item deleted"}