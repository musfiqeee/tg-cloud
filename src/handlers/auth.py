"""Authentication handlers"""
from telegram import Update
from telegram.ext import ContextTypes
from src.database. db import async_session_maker
from src.services.user_service import UserService


async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /start command"""
    user = update.effective_user
    
    async with async_session_maker() as session:
        db_user = await UserService.get_or_create_user(session, user)
    
    welcome_message = f"""
👋 Welcome to Telegram Cloud Storage, {user.first_name}! 

📦 Store all your photos and videos securely in Telegram's cloud. 

🎯 Quick Start:
• Upload files:  Just send me photos or videos
• Create folders: /newfolder <name>
• Search files: /search <query>
• View all files: /myfiles

📚 Need help? Use /help to see all commands. 

Let's get started! 🚀
"""
    
    await update.message.reply_text(welcome_message)


async def help_command(update: Update, context:  ContextTypes.DEFAULT_TYPE):
    """Handle /help command"""
    help_text = """
📖 **Available Commands**

**File Management:**
📤 Send photos/videos to upload them
📥 /download <file_id> - Download a file
📝 /describe <file_id> <text> - Add description
🏷️ /tag <file_id> <tag1> <tag2> - Add tags
📋 /myfiles - List all your files

**Folder Management:**
📁 /newfolder <name> - Create new folder
📂 /folders - List all folders
↔️ /moveto <file_id> <folder_name> - Move file

**Album Management:**
📸 /newalbum <name> - Create new album
🖼️ /albums - List all albums
➕ /addtoalbum <album> <file_id> - Add to album
👀 /viewalbum <album> - View album contents

**Search:**
🔍 /search <query> - Search files

**Other:**
❓ /help - Show this message
ℹ️ /stats - Your storage statistics
"""
    
    await update.message.reply_text(help_text, parse_mode='Markdown')


async def stats_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /stats command - show user statistics"""
    user = update. effective_user
    
    async with async_session_maker() as session:
        from src.services.file_service import FileService
        from src.database.models import Folder, Album
        from sqlalchemy import select, func
        
        db_user = await UserService.get_user_by_telegram_id(session, user.id)
        if not db_user:
            await update.message.reply_text("Please use /start first.")
            return
        
        # Get file count
        file_result = await session.execute(
            select(func.count(File.id)).where(File.user_id == db_user.id)
        )
        file_count = file_result.scalar()
        
        # Get total file size
        size_result = await session.execute(
            select(func.sum(File.file_size)).where(File.user_id == db_user.id)
        )
        total_size = size_result.scalar() or 0
        
        # Get folder count
        folder_result = await session.execute(
            select(func.count(Folder.id)).where(Folder.user_id == db_user. id)
        )
        folder_count = folder_result.scalar()
        
        # Get album count
        album_result = await session.execute(
            select(func.count(Album.id)).where(Album.user_id == db_user.id)
        )
        album_count = album_result.scalar()
        
        # Convert bytes to MB
        total_size_mb = total_size / (1024 * 1024)
        
        stats_message = f"""
📊 **Your Storage Statistics**

📦 Files: {file_count}
💾 Total Size: {total_size_mb:. 2f} MB
📁 Folders: {folder_count}
📸 Albums: {album_count}

Member since: {db_user.created_at.strftime('%Y-%m-%d')}
"""
        
        await update.message.reply_text(stats_message, parse_mode='Markdown')