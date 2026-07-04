#  STT | Dữ liệu/Endpoint gửi lên                            | Kết quả hiện tại (Mã HTTP + Body)                                               | Kết quả đúng mong muốn                                        | Lỗi phát hiện                                                                           
#      |                                                     |                                                                                 |                                                               | 
#  1   |  PUT /orders/999/status  {"status":"SHIPPING"}      | HTTP 200 OK  {"statusCode":200,"message":"Cập nhật thành công","data":null}     | HTTP 404 Not Found** kèm thông báo không tìm thấy đơn hàng    | API không dừng xử lý khi không tìm thấy đơn hàng nên vẫn trả về kết quả thành công.
#      
#  2   |  PUT /orders/1/status   {"status":"TRONG_SANG"}     | HTTP 200 OK   {"error":"Trạng thái không hợp lệ"}                               | HTTP 400 Bad Request** kèm thông báo trạng thái không hợp lệ  | API chỉ trả về thông báo lỗi trong body mà không trả về mã HTTP lỗi theo đúng quy định.

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

orders_db = [
    {"id": 1, "customer_name": "Nguyen Van A", "status": "PENDING"},
    {"id": 2, "customer_name": "Tran Thi B", "status": "SHIPPING"}
]

valid_status = ["PENDING", "SHIPPING", "DELIVERED"]

class StatusUpdate(BaseModel):
    status: str

@app.get("/orders/{order_id}")
def get_order(order_id: int):
    for order in orders_db:
        if order["id"] == order_id:
            return order
    raise HTTPException(status_code=404, detail="Order not found")

@app.put("/orders/{order_id}/status")
def update_order_status(order_id: int, data: StatusUpdate):
    order = None
    for o in orders_db:
        if o["id"] == order_id:
            order = o
            break
    if order is None:
        raise HTTPException(status_code=404, detail="Order not found")
    if data.status not in valid_status:
        raise HTTPException(status_code=400, detail="Trạng thái không hợp lệ")
    order["status"] = data.status
    return {
        "statusCode": 200,
        "message": "Cập nhật thành công",
        "data": order
    }