from fastapi import Depends, FastAPI
from pydantic import BaseModel, Field


app = FastAPI()


class OrderCreate(BaseModel):
    item_id: int
    quantity: int = Field(gt=0, le=100)


def get_current_user():
    return {"username": "steve"}


@app.post("/orders", status_code=201)
async def create_order(
    order: OrderCreate,
    user: dict = Depends(get_current_user),
):
    print("ORDERS", order)
    return {"user": user["username"], "order": order}


@app.get("/check_order", status_code=200)
async def check_order(
    order: OrderCreate,
    user: dict = Depends(get_current_user),
):
    print("check_order", order, user)
    return {"user": user["username"], "order": order}
