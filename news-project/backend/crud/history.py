from datetime import datetime

from sqlalchemy import delete, func, select
from sqlalchemy.ext.asyncio import AsyncSession

from models.history import History
from models.news import News


async def add_news_history(
        db: AsyncSession,
        user_id: int,
        news_id: int
):
    query = select(History).where(History.user_id == user_id, History.news_id == news_id)
    result = await db.execute(query)
    history = result.scalar_one_or_none()

    if history:
        history.view_time = datetime.now()
    else:
        history = History(user_id=user_id, news_id=news_id)
        db.add(history)

    await db.commit()
    await db.refresh(history)
    return history


async def get_history_news_list(
        db: AsyncSession,
        user_id: int,
        page: int = 1,
        page_size: int = 10
):
    offset = (page - 1) * page_size

    total_query = select(func.count()).select_from(History).where(History.user_id == user_id)
    total_result = await db.execute(total_query)
    total = total_result.scalar_one()

    query = (
        select(History, News)
        .join(News, History.news_id == News.id)
        .where(History.user_id == user_id)
        .order_by(History.view_time.desc())
        .offset(offset)
        .limit(page_size)
    )
    result = await db.execute(query)

    history_list = []
    for history, news in result.all():
        history_list.append({
            "id": news.id,
            "title": news.title,
            "image": news.image,
            "author": news.author,
            "publishTime": news.publish_time,
            "views": news.views,
            "historyTime": history.view_time,
            "viewTime": history.view_time,
        })

    return {
        "list": history_list,
        "total": total,
        "page": page,
        "pageSize": page_size,
    }


async def remove_news_history(
        db: AsyncSession,
        user_id: int,
        news_id: int
):
    query = delete(History).where(History.user_id == user_id, History.news_id == news_id)
    result = await db.execute(query)
    await db.commit()
    return result.rowcount > 0


async def clear_news_history(
        db: AsyncSession,
        user_id: int
):
    query = delete(History).where(History.user_id == user_id)
    await db.execute(query)
    await db.commit()
