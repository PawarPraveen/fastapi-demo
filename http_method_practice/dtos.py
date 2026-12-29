from pydantic import BaseModel

class new_Product(BaseModel):
    Id: int
    title: str
    price: float = 0
    count : int = 0