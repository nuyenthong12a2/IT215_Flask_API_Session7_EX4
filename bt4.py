from fastapi import FastAPI,HTTPException ,status 
from pydantic import BaseModel 
app = FastAPI 

orders_dict = {
    1:{"code":"SP001","payment_status":"PAID","method":"BANK_TRANSFER"},
    2:{"code":"SP002","payment_status":"UNPAID","method":"NONE"}
}
class PaymentResponse(BaseModel):
    payment_status:str 
    method:str 
@app.get("/orders/{order_id}/payment",response_model=PaymentResponse)
def get_payment_history(order_id:int):
    try:
        order_payment = orders_dict.get(order_id)
        if not order_payment:
            raise HTTPException (
            status_code = status.HTTP_404_NOT_FOUND,
            detail=f"Đơn hàng với ID {order_id} không tồn tại trên hệ thống."
            )
            return order_payment
    except HTTPException as http_ex:
        raise http_ex 
    except Exception as sys_error:
        raise HTTPException (
            status_code = status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail = "Hệ thống đang gặp sự cố gián đoạn . Vui lòng thử lại sau hoặc liên hệ bộ phận kỹ thuật."
        )