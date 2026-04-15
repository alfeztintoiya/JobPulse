"""
JobPulse - Auth Dependencies
Provides the get_current_user dependency for protected routes.
"""
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
import uuid

from app.core.security import decode_access_token
from app.core.database import get_db
from app.models.user import User
from app.core.logging_config import logger

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/auth/token")

async def get_current_user(
    token: str = Depends(oauth2_scheme), 
    db: AsyncSession = Depends(get_db)
) -> User:
    """Decode JWT and return the current user document from Postgres."""
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    payload = decode_access_token(token)
    if payload is None:
        logger.warning("Failed to decode token")
        raise credentials_exception

    user_id_str = payload.get("sub")
    if user_id_str is None:
        logger.warning("Token missing 'sub' claim")
        raise credentials_exception

    try:
        user_uuid = uuid.UUID(user_id_str)
    except ValueError:
        logger.warning(f"Invalid UUID format in token: {user_id_str}")
        raise credentials_exception

    stmt = select(User).where(User.id == user_uuid)
    result = await db.execute(stmt)
    user = result.scalar_one_or_none()
    
    if user is None:
        logger.warning(f"User not found for ID: {user_uuid}")
        raise credentials_exception

    return user
