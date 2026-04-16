"""
JobPulse - Auth Dependencies
Provides cookie-based JWT extraction and user resolution.
"""
from fastapi import Depends, HTTPException, Request, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
import uuid

from app.core.security import decode_access_token
from app.core.database import get_db
from app.models.user import User
from app.core.logging_config import logger


def get_token_from_cookie(request: Request) -> str:
    """Extract the access_token from HTTP-only cookies."""
    token = request.cookies.get("access_token")
    if not token:
        logger.warning("No access_token cookie found in request")
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated",
        )
    return token


async def get_current_user(
    token: str = Depends(get_token_from_cookie),
    db: AsyncSession = Depends(get_db),
) -> User:
    """Decode JWT from cookie and return the current user from Postgres."""
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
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


async def get_current_active_user(
    current_user: User = Depends(get_current_user),
) -> User:
    """Ensure the authenticated user is also active."""
    if not current_user.is_active:
        logger.warning(f"Inactive user attempted access: {current_user.id}")
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Inactive user",
        )
    return current_user
