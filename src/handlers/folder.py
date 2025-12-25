"""Folder management handlers"""
from telegram import Update
from telegram.ext import ContextTypes
from sqlalchemy import select
from src.database.db import async_session_maker
from src.database.models import Folder, File
from src.services.user_service import UserService
from src.services.file_service import FileService


async def newfolder_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /newfolder command"""
    user = update.effective_user
    
    if not context.args:
        await update.message.reply_text(
            "Usage: /newfolder <folder_name>\n"
            "Example: /newfolder Vacation 2024"
        )
        return
    
    folder_name = ' '.join(context.args)
    
    async with async_session_maker() as session:
        db_user = await UserService.get_user_by_telegram_id(session, user.id)
        if not db_user:
            await update.message.reply_text("Please use /start first.")
            return
        
        # Check if folder already exists
        result = await session.execute(
            select(Folder).where(
                Folder.user_id == db_user.id,
                Folder.name == folder_name
            )
        )
        existing = result.scalar_one_or_none()
        
        if existing:
            await update.message.reply_text(f"❌ Folder '{folder_name}' already exists.")
            return
        
        # Create new folder
        folder = Folder(
            user_id=db_user.id,
            name=folder_name
        )
        session.add(folder)
        await session. commit()
        
        await update.message.reply_text(
            f"✅ Folder '{folder_name}' created successfully!\n\n"
            f"Use /moveto <file_id> {folder_name} to move files here."
        )


async def folders_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /folders command - list all folders"""
    user = update.effective_user
    
    async with async_session_maker() as session:
        db_user = await UserService.get_user_by_telegram_id(session, user.id)
        if not db_user:
            await update.message.reply_text("Please use /start first.")
            return
        
        # Get all folders with file count
        result = await session. execute(
            select(Folder).where(Folder.user_id == db_user.id)
            .order_by(Folder. created_at.desc())
        )
        folders = result.scalars().all()
        
        if not folders:
            await update. message.reply_text(
                "📁 You don't have any folders yet.\n\n"
                "Create one with:  /newfolder <name>"
            )
            return
        
        message = "📁 **Your Folders:**\n\n"
        
        for folder in folders:
            # Count files in folder
            file_count_result = await session.execute(
                select(File).where(File.folder_id == folder.id)
            )
            file_count = len(file_count_result.scalars().all())
            
            message += (
                f"📂 **{folder.name}**\n"
                f"  📊 {file_count} files\n"
                f"  📅 Created: {folder.created_at.strftime('%Y-%m-%d')}\n\n"
            )
        
        await update.message.reply_text(message, parse_mode='Markdown')


async def moveto_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /moveto command - move file to folder"""
    user = update.effective_user
    
    if not context.args or len(context.args) < 2:
        await update.message.reply_text(
            "Usage: /moveto <file_id> <folder_name>\n"
            "Example: /moveto 123 Vacation\n\n"
            "Use /folders to see your folders"
        )
        return
    
    try:
        file_id = int(context. args[0])
        folder_name = ' '.join(context. args[1:])
        
        async with async_session_maker() as session:
            db_user = await UserService.get_user_by_telegram_id(session, user.id)
            if not db_user:
                await update.message.reply_text("Please use /start first.")
                return
            
            # Find folder
            result = await session.execute(
                select(Folder).where(
                    Folder. user_id == db_user. id,
                    Folder. name == folder_name
                )
            )
            folder = result.scalar_one_or_none()
            
            if not folder:
                await update.message. reply_text(
                    f"❌ Folder '{folder_name}' not found.\n"
                    f"Use /newfolder {folder_name} to create it."
                )
                return
            
            # Move file
            file = await FileService.move_file_to_folder(
                session, file_id, db_user.id, folder. id
            )
            
            if file:
                await update. message.reply_text(
                    f"✅ File '{file.filename}' moved to folder '{folder_name}'"
                )
            else:
                await update.message.reply_text("❌ File not found.")
    
    except ValueError:
        await update.message.reply_text("❌ Invalid file ID.  Please use a number.")