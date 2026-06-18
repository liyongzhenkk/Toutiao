import uuid
from datetime import timedelta,datetime

from fastapi import HTTPException
from sqlalchemy import select, update
from sqlalchemy.ext.asyncio import AsyncSession
from schemas.users import UserRequest, UserUpdateRequest
from models.users import User,UserToken
from utils import util


async def get_user_by_username(db: AsyncSession, username: str):
    query = select(User).where(User.username == username)
    result = await db.execute(query)
    return result.scalar_one_or_none()


# 创建用户
async def create_user(db: AsyncSession, user_data: UserRequest):
    # 先密码加密处理 → add
    hashed_password = util.get_hash_psw(user_data.password)
    user = User(username=user_data.username, password=hashed_password)
    db.add(user)
    await db.commit()
    await db.refresh(user)  # 从数据库读回最新的 user
    return user

#生成Token
async def create_token(db: AsyncSession,user_id:int):
    token = str(uuid.uuid4())
    expires_at = datetime.now() + timedelta(days=7)
    query = select(UserToken).where(UserToken.user_id == user_id)
    result = await db.execute(query)
    user_token = result.scalar_one_or_none()

    if user_token:
        # 更新现有 token
        user_token.token = token
        user_token.expires_at = expires_at
    else:
        # 创建新 token
        user_token = UserToken(user_id=user_id, token=token, expires_at=expires_at)
        db.add(user_token)
    
    await db.commit()
    await db.refresh(user_token)
    return user_token.token

async def authenticate_user(db: AsyncSession,username: str, password: str):
    #验证用户名和密码
    user = await get_user_by_username(db, username)
    if not user:
        return None

    if not util.verify_psw(password, user.password):
        return None

    return user


async def get_user_by_token(db: AsyncSession, token: str):
    query = select(UserToken).where(UserToken.token == token)
    result = await db.execute(query)
    db_token = result.scalar_one_or_none()
    if not db_token or db_token.expires_at < datetime.now():
        return None

    query = select(User).where(User.id == db_token.user_id)
    result = await db.execute(query)
    return result.scalar_one_or_none()

#user_crud.update_user(db, user.username, user_data)
# 更新用户信息：update更新 -> 检查是否命中 -> 获取更新后的用户返回
async def update_user(db: AsyncSession, username: str, user_data: UserUpdateRequest):
    # update(User).where(User.username == username).values(字段=值, 字段=值)
    # user_data 是一个Pydantic类型，得到字典 -> ** 解包
    # 没有设置值的不更新
    query = update(User).where(User.username == username).values(**user_data.model_dump(
        exclude_unset=True,
        exclude_none=True
    ))
    result = await db.execute(query)
    await db.commit()
    # 检查更新
    if result.rowcount == 0:
        raise HTTPException(status_code=404, detail="用户不存在")

    # 获取一下更新后的用户
    updated_user = await get_user_by_username(db, username)
    return updated_user

async def change_password(db: AsyncSession, user: User, old_password: str, new_password: str):

    if not util.verify_psw(old_password, user.password):
        raise HTTPException(status_code=401, detail="旧密码错误")
    user.password = util.get_hash_psw(new_password)
    db.add(user)
    await db.commit()
    await db.refresh(user)
    return True















        
