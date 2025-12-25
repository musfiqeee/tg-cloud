"""File download handlers"""
from telegram import Update
from telegram.ext import ContextTypes
from src. database.db import async_session_maker
from src.services.user_service import UserService
from src.services.file_service import FileService


async def download_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /download command"""
    user = update.effective_user
    
    if not context.args:
        await update.message.reply_text(
            "Usage:  /download <file_id>\n"
            "Example: /download 123\n\n"
            "Use /myfiles to see your file IDs"
        )
        return
    
    try:
        file_id = int(context. args[0])
        
        async with async_session_maker() as session:
            db_user = await UserService.get_user_by_telegram_id(session, user.id)
            if not db_user:
                await update.message.reply_text("Please use /start first.")
                return
            
            file = await FileService.get_file_by_id(session, file_id, db_user.id)
            
            if not file:
                await update.message.reply_text("❌ File not found.")
                return
            
            # Send the file back to user
            await update.message.reply_text(f"📥 Downloading:  {file.filename}")
            
            if file.file_type == "photo":
                await context.bot.send_photo(
                    chat_id=update.effective_chat.id,
                    photo=file.telegram_file_id,
                    caption=f"📁 {file.filename}\n{file.description or ''}"
                )
            else:  # video
                await context.bot.send_video(
                    chat_id=update.effective_chat.id,
                    video=file.telegram_file_id,
                    caption=f"📁 {file.filename}\n{file.description or ''}"
                )
    
    except ValueError:
        await update.message.reply_text("❌ Invalid file ID. Please use a number.")
    except Exception as e:
        await update.message.reply_text(f"❌ Error downloading file: {str(e)}")


async def myfiles_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /myfiles command - list all user files"""
    user = update. effective_user
    
    async with async_session_maker() as session:
        db_user = await UserService.get_user_by_telegram_id(session, user.id)
        if not db_user:
            await update.message.reply_text("Please use /start first.")
            return
        
        files = await FileService.get_user_files(session, db_user.id, limit=50)
        
        if not files:
            await update. message.reply_text(
                "📭 You don't have any files yet.\n\n"
                "Send me photos or videos to get started!"
            )
            return
        
        message = "📚 **Your Files** (most recent first):\n\n"
        
        for file in files[:20]:  # Show first 20
            folder_info = f" 📁 {file.folder. name}" if file.folder else ""
            tags_info = f" 🏷️ {', '.join([t.name for t in file.tags])}" if file.tags else ""
            
            message += (
                f"**ID {file.id}**:  {file.filename}\n"
                f"  📅 {file.uploaded_at.strftime('%Y-%m-%d %H:%M')}"
                f"{folder_info}{tags_info}\n\n"
            )
        
        if len(files) > 20:
            message += f"\n_... and {len(files) - 20} more files_"
        
        message += f"\n\nTotal:  {len(files)} files"
        
        await update.message. reply_text(message, parse_mode='Markdown')