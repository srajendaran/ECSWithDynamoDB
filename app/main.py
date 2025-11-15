from fastapi import FastAPI, HTTPException
from dynamo_service import get_item_from_dynamo

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Python ECS API running"}

@app.get("/item/{item_id}")
def read_item(item_id: str):
    item = get_item_from_dynamo(item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return item
