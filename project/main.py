from pathlib import Path
import json
from typing import Any

from fastapi import FastAPI, HTTPException
from models import ProductCreate, ProductUpdate

app = FastAPI(title="Products CRUD API", version="1.0.0")

DATA_FILE = Path(__file__).with_name("products.json")


def load_products() -> list[dict[str, Any]]:
    """Read products from the JSON file."""
    if not DATA_FILE.exists():
        DATA_FILE.write_text("[]", encoding="utf-8")
    try:
        data = json.loads(DATA_FILE.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise RuntimeError("products.json contains invalid JSON") from exc
    if not isinstance(data, list):
        raise RuntimeError("products.json must contain a JSON array")
    return data


def save_products(products: list[dict[str, Any]]) -> None:
    """Persist products to the JSON file."""
    DATA_FILE.write_text(
        json.dumps(products, ensure_ascii=False, indent=4),
        encoding="utf-8",
    )


def next_product_id(products: list[dict[str, Any]]) -> int:
    return max((int(item.get("id", 0)) for item in products), default=0) + 1


@app.get("/")
def root():
    return {"message": "Products CRUD API", "docs": "/docs"}


@app.get("/products")
def get_products():
    return load_products()


@app.post("/products", status_code=201)
def create_product(product: ProductCreate):
    products = load_products()
    new_product = product.model_dump()
    new_product["id"] = next_product_id(products)
    products.append(new_product)
    save_products(products)
    return new_product


@app.put("/products/{product_id}")
def replace_product(product_id: int, product: ProductCreate):
    products = load_products()
    for index, current in enumerate(products):
        if current.get("id") == product_id:
            updated_product = product.model_dump()
            updated_product["id"] = product_id
            products[index] = updated_product
            save_products(products)
            return updated_product
    raise HTTPException(status_code=404, detail="Product not found")


@app.patch("/products/{product_id}")
def update_product_fields(product_id: int, product: ProductUpdate):
    products = load_products()
    for current in products:
        if current.get("id") == product_id:
            changes = product.model_dump(exclude_unset=True, exclude_none=True)
            current.update(changes)
            save_products(products)
            return current
    raise HTTPException(status_code=404, detail="Product not found")


@app.delete("/products/{product_id}")
def delete_product(product_id: int):
    products = load_products()
    for index, current in enumerate(products):
        if current.get("id") == product_id:
            deleted = products.pop(index)
            save_products(products)
            return {"message": "Product deleted", "product": deleted}
    raise HTTPException(status_code=404, detail="Product not found")
