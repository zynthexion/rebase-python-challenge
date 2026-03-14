from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import uvicorn

app = FastAPI()

class Item(BaseModel):
    name: str
    price: float

items = []

@app.get("/items")
def get_items():
    return items

@app.post("/items")
def create_item(item: Item):
    # INTENTIONAL ERROR: Using a local variable 'items' instead of global, or logic error
    # items.append(item) # ERROR: items is not declared as global if it were inside a different function, 
    # but here it depends on scope. Let's make it more obvious.
    
    if item.price < 0:
        # INTENTIONAL ERROR: Wrong status code or missing return
        HTTPException(status_code=400, detail="Price cannot be negative") 
        # Needs to be: raise HTTPException(...)
    
    items.append(item.dict())
    return item

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
