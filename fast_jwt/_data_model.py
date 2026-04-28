from pydantic import BaseModel


class Profile(BaseModel):
    id: int
    username: str
    email: str


class Product(BaseModel):
    id: int
    name: str
    price: float
    discount: float
    discounted_price: float
