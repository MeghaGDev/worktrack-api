from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.schemas.auth import UserRegister
from app.repositories.user_repository import (
    get_user_by_email,
    create_user
)
from app.core.security import hash_password

from app.core.security import verify_password, create_access_token

async def register_user(
    user_data: UserRegister,
    db: AsyncSession
):
    existing_user = await get_user_by_email(
        db,
        user_data.email
    )

    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email already registered"
        )

    hashed_password = hash_password(user_data.password)

    new_user_data = {
        "full_name": user_data.full_name,
        "email": str(user_data.email),
        "hashed_password": hashed_password
    }

    return await create_user(db, new_user_data)


async def login_user(
    email: str,
    password: str,
    db: AsyncSession
):

    user = await get_user_by_email(db, email)

    if user is None:
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    if not user.is_active:
        raise HTTPException(
            status_code=403,
            detail="User account is inactive"
        )

    if not verify_password(
        password,
        user.hashed_password
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    access_token = create_access_token({
        "sub": str(user.id)
    })

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }