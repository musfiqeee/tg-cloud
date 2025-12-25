"""File service for managing file operations"""
from datetime import datetime
from typing import List, Optional
from sqlalchemy import select, or_
from sqlalchemy.ext. asyncio import AsyncSession
from sqlalchemy.orm import selectinload
from src.database.models import File, Tag, Folder


class FileService:
    """Service for file-related operations"""
    
    @staticmethod
    async def create_file(
        session: AsyncSession,
        user_id:  int,
        telegram_file_id: str,
        filename: str,
        file_type: str,
        file_size: int,
        mime_type: str,
        folder_id: Optional[int] = None
    ) -> File:
        """Create a new file record"""
        file = File(
            user_id=user_id,
            telegram_file_id=telegram_file_id,
            filename=filename,
            file_type=file_type,
            file_size=file_size,
            mime_type=mime_type,
            folder_id=folder_id
        )
        session.add(file)
        await session.commit()
        await session.refresh(file)
        return file
    
    @staticmethod
    async def get_file_by_id(session:  AsyncSession, file_id: int, user_id: int) -> Optional[File]:
        """Get file by ID for specific user"""
        result = await session.execute(
            select(File).where(File.id == file_id, File.user_id == user_id)
            .options(selectinload(File.tags), selectinload(File.folder))
        )
        return result. scalar_one_or_none()
    
    @staticmethod
    async def get_user_files(session: AsyncSession, user_id: int, limit: int = 50) -> List[File]:
        """Get all files for a user"""
        result = await session.execute(
            select(File).where(File.user_id == user_id)
            .order_by(File.uploaded_at.desc())
            .limit(limit)
            .options(selectinload(File.tags), selectinload(File.folder))
        )
        return result.scalars().all()
    
    @staticmethod
    async def search_files(
        session: AsyncSession,
        user_id: int,
        query: str,
        limit: int = 50
    ) -> List[File]:
        """Search files by filename, description, or tags"""
        # Search in filename and description
        stmt = select(File).where(
            File.user_id == user_id,
            or_(
                File.filename.ilike(f"%{query}%"),
                File.description.ilike(f"%{query}%")
            )
        ).options(selectinload(File.tags), selectinload(File.folder))
        
        result = await session.execute(stmt. limit(limit))
        files = list(result.scalars().all())
        
        # Also search by tags
        tag_result = await session.execute(
            select(File).join(File.tags).where(
                File.user_id == user_id,
                Tag.name.ilike(f"%{query}%")
            ).options(selectinload(File.tags), selectinload(File.folder))
        )
        tag_files = list(tag_result.scalars().all())
        
        # Combine and deduplicate
        all_files = {f.id: f for f in files + tag_files}
        return list(all_files.values())[:limit]
    
    @staticmethod
    async def update_file_description(
        session: AsyncSession,
        file_id: int,
        user_id: int,
        description: str
    ) -> Optional[File]:
        """Update file description"""
        file = await FileService.get_file_by_id(session, file_id, user_id)
        if file:
            file.description = description
            await session.commit()
            await session.refresh(file)
        return file
    
    @staticmethod
    async def move_file_to_folder(
        session:  AsyncSession,
        file_id: int,
        user_id: int,
        folder_id: Optional[int]
    ) -> Optional[File]:
        """Move file to a folder"""
        file = await FileService.get_file_by_id(session, file_id, user_id)
        if file:
            file.folder_id = folder_id
            await session. commit()
            await session.refresh(file)
        return file