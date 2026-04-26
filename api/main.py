from fastapi import FastAPI
from pydantic import BaseModel

# import uvicorn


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


app = FastAPI()


@app.get("/")
def index():
    return {"message": "Hello World!"}


@app.get("/movies")
def movies():
    return {"message": "This is a movies endpoint!"}


@app.get("/property/{property_id}")
def property(property_id: int):
    return {"message": f"This is a property endpoint for property_id {property_id}!"}


@app.get("/profile/{username}")
def user_profile(username: str):
    return {"message": f"This is a profile endpoint for username {username}!"}


@app.get("/profile")
def profile(id: int):
    return {"message": f"This is a profile endpoint for id {id}!"}


@app.get("/profile/{username}/comments")
def profile_comments(username: str, comment_id: int):
    return {
        "message": f"This is a profile comments endpoint for username {username} and comment_id {comment_id}!"
    }


# POSTS


@app.post("/add_user")
def add_user(profile: Profile):
    return {"message": f"This is an add user endpoint for username {profile.username}!"}


@app.post("/add_product")
def add_product(product: Product):
    product.discounted_price = product.price - (product.price * product.discount) / 100
    return {
        "product_id": product.id,
        "name": product.name,
        "discounted_price": product.discounted_price,
    }


# if __name__ == "__main__":
#     uvicorn.run(app, host="0.0.0.0", port=8080, workers=1, log_config="/bb/libexec/modelmetasvc/log_config.yaml")
