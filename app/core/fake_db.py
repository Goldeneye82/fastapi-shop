products_db = [
    {
        "id": 1,
        "name": "لپ تاپ گیمینگ",
        "description": "پردازنده i7، رم 16 گیگابایت",
        "price": 55000000,
        "stock": 5,
    },
    {
        "id": 2,
        "name": "موس بی سیم",
        "description": "طراحی ارگونومیک مناسب کار طولانی",
        "price": 1200000,
        "stock": 12,
    },
]

_current_id = 2

def get_next_id()->int:
    global _current_id
    _current_id +=1
    return _current_id