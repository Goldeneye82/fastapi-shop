from fastapi import APIRouter, HTTPException, status
from app.core.fake_db import products_db, get_next_id
from app.schemas.product import ProductCreate, ProductUpdate, ProductResponse

router = APIRouter(
    prefix="/products",
    tags=["Products"],
)



# ۱. دریافت لیست تمام محصولات (به همراه قابلیت جستجو با Query Parameter)
@router.get("/",response_model=list[ProductResponse])
def get_produxts(search: str | None = None):
    if search:
        return [
            p for p in products_db
            if search.lower() in p["name"].lower()
        ]
    return products_db



# ۲. دریافت اطلاعات یک محصول با شناسه (Path Parameter)
@router.post("/",response_model=ProductResponse, status_code=status.HTTP_201_CREATED)
def created_product(product_in: ProductCreate):
    new_product = {
        "id": get_next_id(),
        **product_in.model_dump(),
    }
    products_db.append(new_product)
    return new_product



# ۴. ویرایش جزئی یا کلی محصول (PATCH)
@router.patch("/{product_id}", response_model=ProductResponse)
def update_product(product_id: int,product_in: ProductUpdate):
    for product in products_db:
        if product["id"] == product_id:
                        # فقط فیلدهایی که کاربر ارسال کرده را آپدیت می‌کنیم
                        update_data = product_in.model_dump(exclude_unset=True)
                        product.update(update_data)
                        return product
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="محصول مورد نظر پیدا نشد",
        )


    
# ۵. حذف محصول
@router.delete("/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_product(product_id: int):
      for index, product in enumerate(products_db):
            if product["id"] == product_id:
                  products_db.pop(index)
                  return
      raise HTTPException(
          status_code=status.HTTP_404_NOT_FOUND,
          detail="محصول مورد نظر پیدا نشد",
        )