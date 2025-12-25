"""Metadata service for managing tags and file metadata"""
from typing import List
from sqlalchemy import select
from sqlalchemy.ext. asyncio import AsyncSession
from src.database.models import Tag, File


class MetadataService:
    """Service for metadata operations"""
    
    @staticmethod
    async def get_or_create_tag(session: AsyncSession, tag_name: str) -> Tag:
        """Get existing tag or create new one"""
        tag_name = tag_name.lower().strip()
        result = await session.execute(
            select(Tag).where(Tag.name == tag_name)
        )
        tag = result.scalar_one_or_none()
        
        if not tag:
            tag = Tag(name=tag_name)
            session.add(tag)
            await session.commit()
            await session.refresh(tag)
        
        return tag
    
    @staticmethod
    async def add_tags_to_file(
        session: AsyncSession,
        file_id: int,
        user_id: int,
        tag_names: List[str]
    ) -> bool:
        """Add tags to a file"""
        from src.services.file_service import FileService
        
        file = await FileService.get_file_by_id(session, file_id, user_id)
        if not file:
            return False
        
        for tag_name in tag_names: 
            tag = await MetadataService.get_or_create_tag(session, tag_name)
            if tag not in file.tags:
                file.tags.append(tag)
        
        await session.commit()
        return True
    
    @staticmethod
    async def remove_tag_from_file(
        session: AsyncSession,
        file_id: int,
        user_id: int,
        tag_name: str
    ) -> bool:
        """Remove a tag from a file"""
        from src.services.file_service import FileService
        
        file = await FileService.get_file_by_id(session, file_id, user_id)
        if not file:
            return False
        
        tag_name = tag_name.lower().strip()
        file. tags = [tag for tag in file.tags if tag.name != tag_name]
        await session.commit()
        return True
    
    @staticmethod
    async def get_all_user_tags(session: AsyncSession, user_id: int) -> List[Tag]:
        """Get all tags used by a user"""
        result = await session.execute(
            select(Tag).join(Tag.files).where(File.user_id == user_id).distinct()
        )
        return result.scalars().all()