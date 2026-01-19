from fastapi import FastAPI, HTTPException, Query
from typing import Optional
from app.schema.product import ProductCreate, ProductUpdate
from app.service.products import (
    get_all_products,
    get_product_by_id,
    create_product,
    update_product,
    delete_product
)

app = FastAPI(title="FastAPI Ecommerce API")

@app.get("/")
def root():
    return {"message": "FastAPI + MongoDB running 🚀"}

# ---------- READ ALL ----------
@app.get("/products")
async def read_products(
    is_active: Optional[bool] = Query(None),
    sort_price: Optional[str] = Query(None, regex="^(asc|desc)$"),
    page: int = Query(1, ge=1),
    limit: int = Query(5, ge=1, le=50)
):
    return await get_all_products(
        is_active=is_active,
        sort_price=sort_price,
        page=page,
        limit=limit
    )

# ---------- READ ONE ----------
@app.get("/products/{product_id}")
async def read_product(product_id: str):
    product = await get_product_by_id(product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product

# ---------- CREATE ----------
@app.post("/products")
async def add_product(product: ProductCreate):
    return await create_product(product.model_dump())

# ---------- UPDATE ----------
@app.put("/products/{product_id}")
async def edit_product(product_id: str, product: ProductUpdate):
    updated = await update_product(
        product_id,
        product.model_dump(exclude_unset=True)
    )
    if not updated:
        raise HTTPException(status_code=404, detail="Product not found")
    return updated

# ---------- DELETE ----------
@app.delete("/products/{product_id}")
async def remove_product(product_id: str):
    deleted = await delete_product(product_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Product not found")
    return {"message": "Product deleted successfully"}
