from sqlalchemy import delete, func, select
from sqlalchemy.ext.asyncio import AsyncSession

from models.favorite import Favorite
from models.news import News


# 检查收藏状态：当前用户 是否 收藏了这一条新闻
async def is_news_favorite(
        db: AsyncSession,
        user_id: int,
        news_id: int
):
    query = select(Favorite).where(Favorite.user_id == user_id, Favorite.news_id == news_id)
    result = await db.execute(query)
    # 是否有收藏记录
    return result.scalar_one_or_none() is not None


async def add_news_favorite(
        db: AsyncSession,
        user_id: int,
        news_id: int
):
    # query = select(Favorite).where(Favorite.user_id == user_id, Favorite.news_id == news_id)
    # result = await db.execute(query)
    # favorite = result.scalar_one_or_none()
    # if favorite:
    #     return favorite

    favorite =  Favorite(user_id=user_id, news_id=news_id)
    db.add(favorite)
    await db.commit()
    await db.refresh(favorite)
    return favorite


async def get_favorite_news_list(
        db: AsyncSession,
        user_id: int,
        page: int = 1,
        page_size: int = 10
):
    offset = (page - 1) * page_size

    total_query = select(func.count()).select_from(Favorite).where(Favorite.user_id == user_id)
    total_result = await db.execute(total_query)
    total = total_result.scalar_one()

    query = (
        select(Favorite, News)
        .join(News, Favorite.news_id == News.id)
        .where(Favorite.user_id == user_id)
        .order_by(Favorite.created_at.desc())
        .offset(offset)
        .limit(page_size)
    )
    result = await db.execute(query)

    favorite_list = []
    for favorite, news in result.all():
        favorite_list.append({
            "id": news.id,
            "title": news.title,
            "image": news.image,
            "author": news.author,
            "publishTime": news.publish_time,
            "views": news.views,
            "favoriteTime": favorite.created_at,
        })

    return {
        "list": favorite_list,
        "total": total,
        "page": page,
        "pageSize": page_size,
    }


async def remove_news_favorite(
        db: AsyncSession,
        user_id: int,
        news_id: int
):
    query = delete(Favorite).where(Favorite.user_id == user_id, Favorite.news_id == news_id)
    result = await db.execute(query)
    await db.commit()
    return result.rowcount > 0


async def clear_news_favorites(
        db: AsyncSession,
        user_id: int
):
    query = delete(Favorite).where(Favorite.user_id == user_id)
    await db.execute(query)
    await db.commit()
