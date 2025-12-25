"""Album management handlers"""
from telegram import Update
from telegram.ext import ContextTypes
from sqlalchemy import select
from sqlalchemy.orm import selectinload
from src.database. db import async_session_maker
from src.database.models import Album
from src. services.user_service import UserService
from src.services.file_service import FileService


async def newalbum_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /newalbum command"""
    user = update.effective_user
    
    if not context.args:
        await update.message.reply_text(
            "Usage:  /newalbum <album_name>\n"
            "Example: /newalbum Summer Memories"
        )
        return
    
    album_name = ' '. join(context.args)
    
    async with async_session_maker() as session:
        db_user = await UserService.get_user_by_telegram_id(session, user.id)
        if not db_user: 
            await update.message.reply_text("Please use /start first.")
            return
        
        # Check if album exists
        result = await session.execute(
            select(Album).where(
                Album.user_id == db_user.id,
                Album.name == album_name
            )
        )
        existing = result. scalar_one_or_none()
        
        if existing: 
            await update.message.reply_text(f"❌ Album '{album_name}' already exists.")
            return
        
        # Create album
        album = Album(
            user_id=db_user. id,
            name=album_name
        )
        session.add(album)
        await session.commit()
        
        await update.message.reply_text(
            f"✅ Album '{album_name}' created successfully!\n\n"
            f"Add files with: /addtoalbum {album_name} <file_id>"
        )


async def albums_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /albums command - list all albums"""
    user = update.effective_user
    
    async with async_session_maker() as session:
        db_user = await UserService.get_user_by_telegram_id(session, user.id)
        if not db_user: 
            await update.message.reply_text("Please use /start first.")
            return
        
        result = await session.execute(
            select(Album).where(Album.user_id == db_user. id)
            .options(selectinload(Album.files))
            .order_by(Album.created_at.desc())
        )
        albums = result.scalars().all()
        
        if not albums:
            await update. message.reply_text(
                "📸 You don't have any albums yet.\n\n"
                "Create one with: /newalbum <name>"
            )
            return
        
        message = "📸 **Your Albums:**\n\n"
        
        for album in albums:
            file_count = len(album.files)
            
            message += (
                f"🖼️ **{album.name}**\n"
                f"  📊 {file_count} files\n"
                f"  📅 Created:  {album.created_at.strftime('%Y-%m-%d')}\n\n"
            )
        
        await update.message.reply_text(message, parse_mode='Markdown')


async def addtoalbum_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /addtoalbum command"""
    user = update. effective_user
    
    if not context.args or len(context.args) < 2:
        await update.message.reply_text(
            "Usage: /addtoalbum <album_name> <file_id>\n"
            "Example:  /addtoalbum Vacation 123"
        )
        return
    
    try:
        album_name = context.args[0]
        file_id = int(context.args[1])
        
        async with async_session_maker() as session:
            db_user = await UserService.get_user_by_telegram_id(session, user.id)
            if not db_user:
                await update.message.reply_text("Please use /start first.")
                return
            
            # Find album
            result = await session.execute(
                select(Album).where(
                    Album. user_id == db_user. id,
                    Album.name == album_name
                ).options(selectinload(Album.files))
            )
            album = result.scalar_one_or_none()
            
            if not album:
                await update.message.reply_text(f"❌ Album '{album_name}' not found.")
                return
            
            # Find file
            file = await FileService.get_file_by_id(session, file_id, db_user.id)
            
            if not file:
                await update.message.reply_text("❌ File not found.")
                return
            
            # Add file to album
            if file not in album.files:
                album.files.append(file)
                await session.commit()
                await update.message.reply_text(
                    f"✅ File '{file.filename}' added to album '{album_name}'"
                )
            else:
                await update.message.reply_text(
                    f"ℹ️ File is already in album '{album_name}'"
                )
    
    except ValueError:
        await update. message.reply_text("❌ Invalid file ID. Please use a number.")


async def viewalbum_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /viewalbum command"""
    user = update.effective_user
    
    if not context.args:
        await update.message.reply_text(
            "Usage: /viewalbum <album_name>\n"
            "Example: /viewalbum Vacation"
        )
        return
    
    album_name = ' '.join(context.args)
    
    async with async_session_maker() as session:
        db_user = await UserService.get_user_by_telegram_id(session, user.id)
        if not db_user:
            await update.message. reply_text("Please use /start first.")
            return
        
        result = await session.execute(
            select(Album).where(
                Album.user_id == db_user.id,
                Album. name == album_name
            ).options(selectinload(Album. files))
        )
        album = result.scalar_one_or_none()
        
        if not album:
            await update. message.reply_text(f"❌ Album '{album_name}' not found.")
            return
        
        if not album.files:
            await update.message.reply_text(
                f"📭 Album '{album_name}' is empty.\n\n"
                f"Add files with: /addtoalbum {album_name} <file_id>"
            )
            return
        
        message = f"🖼️ **Album:  {album_name}**\n\n"
        
        for file in album.files[: 10]:  # Show first 10
            message += f"**ID {file.id}**: {file.filename}\n"
        
        if len(album.files) > 10:
            message += f"\n_...and {len(album.files) - 10} more files_"
        
        message += f"\n\nTotal:  {len(album.files)} files"
        
        await update. message.reply_text(message, parse_mode='Markdown')