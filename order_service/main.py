from fastapi import FastAPI, HTTPException
from db import OrderDB
from order_book import OrderBook
from models import OrderRequest, Order, OrderModifyRequest

app = FastAPI(title="Order Service")

db = OrderDB()
order_book = OrderBook(db)

@app.post("/orders", response_model=dict)
def place_order(request: OrderRequest):
    try:
        order_id = order_book.place_order(request)
        return {"order_id": order_id}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/orders/{order_id}", response_model=Order)
def get_order(order_id: int):
    order = order_book.fetch_order(order_id)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    return order

@app.get("/orders", response_model=list[Order])
def get_all_orders():
    return order_book.get_all_orders()

@app.delete("/orders/{order_id}")
def cancel_order(order_id: int):
    success = order_book.cancel_order(order_id)
    if not success:
        raise HTTPException(status_code=404, detail="Order not found or already canceled")
    return {"status": "cancelled"}

@app.get("/trades")
def get_trades():
    return order_book.get_all_trades()

@app.put("/orders/{order_id}")
def modify_order(order_id: int, request: OrderModifyRequest):
    success = order_book.modify_order(order_id, request.price)
    if not success:
        raise HTTPException(status_code=404, detail="Order not found or cannot be modified")
    return {"status": "modified", "order_id": order_id, "new_price": request.price}
