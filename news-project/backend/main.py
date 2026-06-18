from fastapi import APIRouter,FastAPI
from routers import news, users, favorite, history
from utils.exception_handlers import register_exception_handlers
from fastapi.middleware.cors import CORSMiddleware
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
@app.get("/")
async def root():
    return {"message": "Hello World"}

#注册异常处理
register_exception_handlers(app)

#挂载路由/ 注册路由
app.include_router(news.router)
app.include_router(users.router)
app.include_router(favorite.router)

app.include_router(history.router)









