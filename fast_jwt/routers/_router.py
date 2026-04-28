from __future__ import annotations

import logging

from fastapi import APIRouter

from .._data_model import Profile, Product


logger = logging.getLogger(__name__)

router = APIRouter()


@router.get("/")
def index():
    logger.info("Index endpoint called")
    return {"message": "Index endpoint"}


@router.get("/movies")
def movies():
    return {"message": "This is a movies endpoint!"}


@router.get("/property/{property_id}")
def property(property_id: int):
    return {"message": f"This is a property endpoint for property_id {property_id}!"}


@router.get("/profile/{username}")
def user_profile(username: str):
    return {"message": f"This is a profile endpoint for username {username}!"}


@router.get("/profile")
def profile(id: int):
    return {"message": f"This is a profile endpoint for id {id}!"}


@router.get("/profile/{username}/comments")
def profile_comments(username: str, comment_id: int):
    return {
        "message": f"This is a profile comments endpoint for username {username} and comment_id {comment_id}!"
    }


@router.post("/add_user")
def add_user(profile: Profile):
    return {"message": f"This is an add user endpoint for username {profile.username}!"}


@router.post("/add_product")
def add_product(product: Product):
    product.discounted_price = product.price - (product.price * product.discount) / 100
    return {
        "product_id": product.id,
        "name": product.name,
        "discounted_price": product.discounted_price,
    }
