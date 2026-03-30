from pydantic import BaseModel

class UserCreate(BaseModel):
    email: str
    password: str

class ProductCreate(BaseModel):
    name: str
    price: int
    description: str
    stock: int

class CartAdd(BaseModel):
    product_id: int
    quantity: int


class ProductOut(BaseModel):
    id: int
    name: str
    price: int
    description: str
    stock: int

    class Config:
        from_attributes = True


class CartItemOut(BaseModel):
    id: int
    user_id: int
    product_id: int
    quantity: int

    class Config:
        from_attributes = True


class OrderOut(BaseModel):
    id: int
    user_id: int
    total_price: int
    status: str
    payment_status: str

    class Config:
        from_attributes = True


class InventoryUpdate(BaseModel):
    stock: int


class PaymentCreate(BaseModel):
    method: str = "mock"


class PaymentOut(BaseModel):
    id: int
    order_id: int
    user_id: int
    amount: int
    status: str
    method: str

    class Config:
        from_attributes = True
