from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from config.db_conf import get_db
from crud.favorite import (
    add_news_favorite,
    clear_news_favorites,
    get_favorite_news_list,
    is_news_favorite,
    remove_news_favorite,
)
from models.users import User
from schemas.favorite import FavoriteCheckResponse, FavoriteRequest
from utils.auth import get_current_user
from utils.response import success_response

router = APIRouter(prefix="/api/favorite", tags=["favorite"])

@router.get("/list")
async def get_favorite_list(
        page: int = Query(1, ge=1),
        page_size: int = Query(10, alias="pageSize", ge=1),
        user: User = Depends(get_current_user),
        db: AsyncSession = Depends(get_db)
):
    favorite_list = await get_favorite_news_list(db, user.id, page, page_size)
    return success_response(message="获取收藏列表成功", data=favorite_list)


@router.post("/add")
async def add_favorite(
        favorite_data: FavoriteRequest,
        user: User = Depends(get_current_user),
        db: AsyncSession = Depends(get_db)
):
    await add_news_favorite(db, user.id, favorite_data.news_id)
    return success_response(
        message="收藏成功",
        data=FavoriteCheckResponse(isFavorite=True)
    )


@router.delete("/remove")
async def remove_favorite(
        news_id: int = Query(..., alias="newsId"),
        user: User = Depends(get_current_user),
        db: AsyncSession = Depends(get_db)
):
    await remove_news_favorite(db, user.id, news_id)
    return success_response(
        message="取消收藏成功",
        data=FavoriteCheckResponse(isFavorite=False)
    )


@router.delete("/clear")
async def clear_favorites(
        user: User = Depends(get_current_user),
        db: AsyncSession = Depends(get_db)
):
    await clear_news_favorites(db, user.id)
    return success_response(message="清空收藏成功")



