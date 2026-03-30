# E-commerce Backend API

A simple FastAPI backend for an e-commerce application with authentication, products, cart, orders, mock payments, inventory management, and order history.

## Features

- User registration and login
- Products API
- Add to cart
- Create orders
- Mock payment flow
- Inventory management
- Order history
- Swagger UI for API testing

## Tech Stack

- Python
- FastAPI
- SQLAlchemy
- SQLite
- Passlib
- JWT authentication

## Project Structure

```text
app/
  auth.py
  database.py
  dependencies.py
  main.py
  models.py
  schemas.py
  routes/
    user.py
    product.py
    cart.py
    order.py
    payment.py
```

## Setup

1. Create and activate a virtual environment.
2. Install dependencies.
3. Start the FastAPI server.

Example commands on Windows PowerShell:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install fastapi uvicorn sqlalchemy python-jose passlib python-multipart pbkdf2
python -m uvicorn app.main:app --reload
```

If port `8000` is already in use, run:

```powershell
python -m uvicorn app.main:app --reload --port 8001
```

## API Docs

- Swagger UI: `http://127.0.0.1:8000/docs`
- Alternative if using a different port: `http://127.0.0.1:8001/docs`

## Main Endpoints

### Auth

- `POST /register`
- `POST /login`

### Products

- `POST /products/`
- `GET /products/`
- `PATCH /products/{product_id}/inventory`

### Cart

- `POST /cart/add`
- `GET /cart/`

### Orders

- `POST /orders/`
- `GET /orders/`

### Payments

- `POST /payments/{order_id}`
- `GET /payments/`

## Example Flow In Swagger

1. Register a user with `POST /register`
2. Login using `Authorize`
3. Create a product with stock using `POST /products/`
4. Check products using `GET /products/`
5. Add a product to cart using `POST /cart/add`
6. Create an order using `POST /orders/`
7. Pay for the order using `POST /payments/{order_id}`
8. View order history using `GET /orders/`
9. View payment history using `GET /payments/`

## Example Product Payload

```json
{
  "name": "Shoes",
  "price": 2000,
  "description": "Running shoes",
  "stock": 10
}
```

## Example Add To Cart Payload

```json
{
  "product_id": 1,
  "quantity": 1
}
```

## Example Inventory Update Payload

```json
{
  "stock": 25
}
```

## Authentication Notes

- Protected endpoints require login.
- In Swagger, click `Authorize`.
- Enter your email in the `username` field.
- Enter your password in the `password` field.

## Current Limitations

- Uses SQLite for local development
- Payment is mocked
- No automated tests yet
- No admin role separation yet
- Database schema updates are basic and not full migrations

## Future Improvements

- Add automated tests
- Add admin roles for product and inventory management
- Use Alembic migrations
- Improve validation and error handling
- Store order item details separately
- Move secrets to environment variables
