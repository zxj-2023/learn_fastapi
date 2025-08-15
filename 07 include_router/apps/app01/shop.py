from fastapi import APIRouter

shop=APIRouter()

@shop.get("/food")
def shop_food():
    return {"food":"shop food"}

@shop.get("/drink")
def shop_drink():
    return {"drink":"shop drink"}