
from fastapi import APIRouter,Depends,Query,HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from config.db_conf import get_db
from crud import news

router = APIRouter(prefix='/api/news',tags=['news'])

#接口实现流程
#1。模块化路由→API接口规范档
#2.定义模型类→数据库表（数据库设计档）
#3，在crUd件夹里创建件，封装操作数据库的法#4.在路由处理函数里面调用crud封装好的方法，响应结果

@router.get('/categories')
async def get_categories(skip: int=0,limit: int=100,db: AsyncSession = Depends(get_db)):
    categories = await news.get_categories(db,skip,limit)

    return {
        "code" : 200,
        "message" : "获取新闻分类成功",
        "data" : categories
    }

@router.get('/list')
async def get_news_list(
        category_id : int = Query(...,alias="categoryId"),
        page :int = 1,
        page_size :int = Query(10,alias="pageSize"),
        db:AsyncSession = Depends(get_db)
):

    offset = (page - 1) * page_size
    news_list = await news.get_news_lists(db, category_id, offset, page_size)
    news_count = await news.get_news_count(db,category_id)
    has_more = (offset+len(news_list)) < news_count
    return{
        "code":200,
        "message":"return success",
        "data": {
            "list":news_list,
            "total":news_count,
            "hasMore":has_more
        }

    }

@router.get("/detail")
async def get_news_detail(
        news_id : int = Query(...,alias='id'),
        db : AsyncSession = Depends(get_db)
):
    news_detail = await news.get_news_detail1(db,news_id)
    related_news = await news.get_related_news(db,news_id,news_detail.category_id)
    if not news_detail:
        raise HTTPException(status_code= 404, detail='新闻不存在')

    await news.add_news_view(db,news_id)
    return {
        "code": 200,
        "message": "success",
        "data": {
            "id": news_detail.id,
            "title": news_detail.title,
            "content": news_detail.content,
            "image": news_detail.image,
            "author": news_detail.author,
            "publishTime": news_detail.publish_time,
            "categoryId": news_detail.category_id,
            "views": news_detail.views,
            "relatedNews": related_news
        }
    }











