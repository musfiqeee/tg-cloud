"""User service for managing user operations"""
from datetime import datetime
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from src. database.models import User


class UserService:
    """Service for user-related operations"""
    
    @staticmethod
    async def get_or_create_user(session: AsyncSession, telegram_user) -> User:
        """Get existing user or create new one"""
        result = await session.execute(
            select(User).where(User.telegram_user_id == telegram_user.id)
        )
        user = result.scalar_one_or_none()
        
        if not user:
            user = User(
                telegram_user_id=telegram_user.id,
                username=telegram_user.username,
                first_name=telegram_user.first_name,
                last_name=telegram_user. last_name
            )
            session.add(user)
            await session.commit()
            await session.refresh(user)
        else:
            # Update last active time
            user. last_active = datetime.utcnow()
            await session. commit()
        
        return user
    
    @staticmethod
    async def get_user_by_telegram_id(session: AsyncSession, telegram_user_id: int) -> User:
        """Get user by Telegram ID"""
        result = await session.execute(
            select(User).where(User.telegram_user_id == telegram_user_id)
        )
        return result.scalar_one_or_none()