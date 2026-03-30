from sqlalchemy import create_engine, inspect, text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "sqlite:///./ecommerce.db"  # use PostgreSQL later

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})

SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)

Base = declarative_base()


def ensure_schema_updates() -> None:
    inspector = inspect(engine)

    if inspector.has_table("products"):
        product_columns = {column["name"] for column in inspector.get_columns("products")}
        if "stock" not in product_columns:
            with engine.begin() as connection:
                connection.execute(text("ALTER TABLE products ADD COLUMN stock INTEGER DEFAULT 0"))

    if inspector.has_table("orders"):
        order_columns = {column["name"] for column in inspector.get_columns("orders")}
        with engine.begin() as connection:
            if "status" not in order_columns:
                connection.execute(text("ALTER TABLE orders ADD COLUMN status VARCHAR DEFAULT 'created'"))
            if "payment_status" not in order_columns:
                connection.execute(text("ALTER TABLE orders ADD COLUMN payment_status VARCHAR DEFAULT 'pending'"))
