"""Search handlers"""
from telegram import Update
from telegram.ext import ContextTypes
from src.database. db import async_session_maker
from src.services.user_service import UserService
from src.services.file_service import FileService


async def search_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /search command"""
    user = update.effective_user
    
    if not context.args:
        await update.message. reply_text(
            "Usage: /search <query>\n"
            "Example: /search vacation\n\n"
            "Search in filenames, descriptions, and tags."
        )
        return
    
    query = ' '.join(context.args)
    
    async with async_session_maker() as session:
        db_user = await UserService.get_user_by_telegram_id(session, user.id)
        if not db_user:
            await update.message.reply_text("Please use /start first.")
            return
        
        files = await FileService.search_files(session, db_user.id, query, limit=20)
        
        if not files:
            await update. message.reply_text(
                f"🔍 No files found for:  '{query}'\n\n"
                f"Try different keywords or check your spelling."
            )
            return
        
        message = f"🔍 **Search Results for '{query}':**\n\n"
        
        for file in files:
            folder_info = f" 📁 {file.folder.name}" if file.folder else ""
            tags_info = f" 🏷️ {', '.join([t.name for t in file.tags])}" if file.tags else ""
            desc_preview = f"\n  💬 {file.description[:50]}..." if file.description else ""
            
            message += (
                f"**ID {file.id}**: {file.filename}\n"
                f"  📅 {file.uploaded_at.strftime('%Y-%m-%d')}"
                f"{folder_info}{tags_info}{desc_preview}\n\n"
            )
        
        message += f"\nFound {len(files)} file(s)"
        
        await update.message.reply_text(message, parse_mode='Markdown')