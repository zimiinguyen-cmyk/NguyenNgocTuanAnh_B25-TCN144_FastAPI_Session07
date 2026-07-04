# STT  |  Dữ liệu gửi lên  |  Kết quả hiện tại (Mã HTTP + Body)                                                                                   |  Kết quả đúng mong muốn                                            |  Lỗi phát hiện
#      |                   |                                                                                                                      |                                                                    |
# 1    |  order_id = 999   |  HTTP 200 OK                                                                                                         |  HTTP 404 Not Found kèm thông báo không tìm thấy đơn hàng          |  Chưa xử lý đúng khi order_id không tồn tại.
#      |                   |   {"message":"Order not found"}                                                                                      |                                                                    |
#      |                   |                                                                                                                      |                                                                    |
# 2    |  order_id = 1     |  HTTP 200 OK                                                                                                         |  HTTP 200 OK                                                       |  Chưa loại bỏ các trường thông tin cần được bảo mật trước khi trả kết quả.
#      |                   |   {"id":1,"customer_name":"Nguyen Van A","total_amount":1500000.0,"profit_margin":0.25,"supplier_id":"SUP_DELL_01"}  |   {"id":1,"customer_name":"Nguyen Van A","total_amount":1500000.0} |

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

orders_db = [
    {
        "id": 1,
        "customer_name": "Nguyen Van A",
        "total_amount": 1500000.0,
        "profit_margin": 0.25,
        "supplier_id": "SUP_DELL_01"
    },
    {
        "id": 2,
        "customer_name": "Tran Thi B",
        "total_amount": 350000.0,
        "profit_margin": 0.30,
        "supplier_id": "SUP_LOGI_02"
    }
]

class Order(BaseModel):
    id: int
    customer_name: str
    total_amount: float

@app.get("/orders/{order_id}", response_model=Order)
def get_order_detail(order_id: int):
    for order in orders_db:
        if order["id"] == order_id:
            return {
                "id": order["id"],
                "customer_name": order["customer_name"],
                "total_amount": order["total_amount"]
            }
    raise HTTPException(status_code=404, detail="Order not found")