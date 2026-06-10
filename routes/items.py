from fastapi import APIRouter
from config_logger import logger
router = APIRouter(prefix="/items")

@router.get("/items")
def get_query_param(username: str):
    logger.info(f"GET /items, username query: {username}")
    return {"msg": f"query param: {username}"}

@router.get("/items/{username}")
def get_path_param(username: str):
    return {"msg": f"path param: {username}"}

@router.get("/")
def get_root():
    return {"msg": "Server running"}

@router.post("/")
def post_root(data: dict):
    return {"msg": "post root", "body": data}
