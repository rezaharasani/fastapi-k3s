from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="FastAPI K3s Deployment")


class Item(BaseModel):
    id: int
    name: str


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/items/{item_id}", response_model=Item)
def read_item(item_id: int):
    return Item(id=item_id, name=f"Item {item_id}")
