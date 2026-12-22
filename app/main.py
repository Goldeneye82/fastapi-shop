from fastapi import FastAPI
from app.routers import products

app = FastAPI( 
    title="FastAPI Shop API",
    description="بک اند فروشگاه اینترنتی برای نمونه کار",
    version="0.1.0",
)

app.include_router(products.router)



@app.get("/", tags=["Health Check"])
def health_check():
    return {"status": "ok", "message": "فروشگاه فعال است"}