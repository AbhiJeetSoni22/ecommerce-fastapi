from typing import Optional, Dict
from bson import ObjectId
from app.database.db import product_collection

# ---------- helpers ----------
def serialize_product(product: Dict) -> Dict:
    product["_id"] = str(product["_id"])
    return product

# ---------- READ ALL ----------
async def get_all_products(
    is_active: Optional[bool] = None,
    sort_price: Optional[str] = None,
    page: int = 1,
    limit: int = 5
) -> Dict:
    query = {}
    if is_active is not None:
        query["isActive"] = is_active

    sort = []
    if sort_price == "asc":
        sort.append(("price", 1))
    elif sort_price == "desc":
        sort.append(("price", -1))

    skip = (page - 1) * limit

    cursor = (
        product_collection
        .find(query)
        .sort(sort)
        .skip(skip)
        .limit(limit)
    )

    products = [serialize_product(p) async for p in cursor]
    total = await product_collection.count_documents(query)

    return {
        "total": total,
        "page": page,
        "limit": limit,
        "products": products
    }

# ---------- READ ONE ----------
async def get_product_by_id(product_id: str):
    product = await product_collection.find_one(
        {"_id": ObjectId(product_id)}
    )
    return serialize_product(product) if product else None

# ---------- CREATE ----------
async def create_product(product: Dict):
    result = await product_collection.insert_one(product)
    product["_id"] = str(result.inserted_id)
    return product

# ---------- UPDATE ----------
async def update_product(product_id: str, updated_data: Dict):
    result = await product_collection.find_one_and_update(
        {"_id": ObjectId(product_id)},
        {"$set": updated_data},
        return_document=True
    )
    return serialize_product(result) if result else None

# ---------- DELETE ----------
async def delete_product(product_id: str) -> bool:
    result = await product_collection.delete_one(
        {"_id": ObjectId(product_id)}
    )
    return result.deleted_count == 1
