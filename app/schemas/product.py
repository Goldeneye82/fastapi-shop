from pydantic import BaseModel, Field



class ProductBase(BaseModel):
    name: str = Field(..., min_length=2, max_length=100, examples=["کیبورد مکانیکال"])
    description: str | None = Field(default=None, max_length=500, examples=["دارای نورپردازی RGB"])
    price: int = Field(..., gt=0, description="قیمت به تومان (باید بیشتر از صفر باشد)")
    stock: int = Field(default=0, ge=0, description="موجودی انبار (نمی‌تواند منفی باشد)")



class ProductCreate(ProductBase):
    pass


class ProductUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=2, max_length=100)
    description: str | None = Field(default=None, max_length=500)
    price: int | None = Field(default=None, gt=0)
    stock: int | None = Field(default=None, ge=0)



class ProductResponse(ProductBase):
    id: int