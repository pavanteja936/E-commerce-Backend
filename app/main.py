from fastapi import FastAPI
from .database import Base, engine, ensure_schema_updates
from .routes import user, product, cart, order, payment

app = FastAPI()

Base.metadata.create_all(bind=engine)
ensure_schema_updates()

app.include_router(user.router)
app.include_router(product.router, prefix="/products")
app.include_router(cart.router, prefix="/cart")
app.include_router(order.router, prefix="/orders")
app.include_router(payment.router, prefix="/payments")

@app.get("/")
def home():
    return {"msg": "E-commerce API running"}
