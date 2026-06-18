from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from config.db_conf import get_db
from crud.history import (
    add_news_history,
    clear_news_history,
    get_history_news_list,
    remove_news_history,
)
from models.users import User
from schemas.history import HistoryRequest
from utils.auth import get_current_user
from utils.response import success_response

router = APIRouter(prefix="/api/history", tags=["history"])


@router.get("/list")
async def get_history_list(
        page: int = Query(1, ge=1),
        page_size: int = Query(10, alias="pageSize", ge=1),
        user: User = Depends(get_current_user),
        db: AsyncSession = Depends(get_db)
):
    history_list = await get_history_news_list(db, user.id, page, page_size)
    return success_response(message="获取历史列表成功", data=history_list)


@router.post("/add")
async def add_history(
        history_data: HistoryRequest,
        user: User = Depends(get_current_user),
        db: AsyncSession = Depends(get_db)
):
    await add_news_history(db, user.id, history_data.news_id)
    return success_response(message="添加历史成功")


@router.delete("/remove")
async def remove_history(
        news_id: int = Query(..., alias="newsId"),
        user: User = Depends(get_current_user),
        db: AsyncSession = Depends(get_db)
):
    await remove_news_history(db, user.id, news_id)
    return success_response(message="删除历史成功")


@router.delete("/delete/{news_id}")
async def delete_history(
        news_id: int,
        user: User = Depends(get_current_user),
        db: AsyncSession = Depends(get_db)
):
    await remove_news_history(db, user.id, news_id)
    return success_response(message="删除历史成功")


@router.delete("/clear")
async def clear_history(
        user: User = Depends(get_current_user),
        db: AsyncSession = Depends(get_db)
):
    await clear_news_history(db, user.id)
    return success_response(message="清空历史成功")
