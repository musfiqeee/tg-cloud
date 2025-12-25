"""Main bot initialization and configuration"""
import logging
from telegram.ext import Application, CommandHandler, MessageHandler, filters

from src.config import config
from src.database.db import init_db
from src.handlers import (
    start_command,
    help_command,
    stats_command,
    handle_photo,
    handle_video,
    handle_document,
    describe_command,
    tag_command,
    download_command,
    myfiles_command,
    newfolder_command,
    folders_command,
    moveto_command,
    search_command,
    newalbum_command,
    albums_command,
    addtoalbum_command,
    viewalbum_command,
)

logger = logging.getLogger(__name__)


async def post_init(application: Application):
    """Initialize database after bot starts"""
    await init_db()
    logger.info("Database initialized successfully")


def main():
    """Start the bot"""
    # Validate configuration
    config.validate()
    
    # Create application
    application = Application.builder().token(config. TELEGRAM_BOT_TOKEN).post_init(post_init).build()
    
    # Register command handlers
    application.add_handler(CommandHandler("start", start_command))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("stats", stats_command))
    
    # File management commands
    application.add_handler(CommandHandler("describe", describe_command))
    application.add_handler(CommandHandler("tag", tag_command))
    application.add_handler(CommandHandler("download", download_command))
    application.add_handler(CommandHandler("myfiles", myfiles_command))
    
    # Folder commands
    application.add_handler(CommandHandler("newfolder", newfolder_command))
    application.add_handler(CommandHandler("folders", folders_command))
    application.add_handler(CommandHandler("moveto", moveto_command))
    
    # Search command
    application.add_handler(CommandHandler("search", search_command))
    
    # Album commands
    application.add_handler(CommandHandler("newalbum", newalbum_command))
    application.add_handler(CommandHandler("albums", albums_command))
    application.add_handler(CommandHandler("addtoalbum", addtoalbum_command))
    application.add_handler(CommandHandler("viewalbum", viewalbum_command))
    
    # Message handlers for file uploads
    application.add_handler(MessageHandler(filters.PHOTO, handle_photo))
    application.add_handler(MessageHandler(filters.VIDEO, handle_video))
    application.add_handler(MessageHandler(filters.Document.ALL, handle_document))
    
    # Start the bot
    logger.info("Starting Telegram Cloud Storage Bot...")
    application.run_polling(allowed_updates=["message", "callback_query"])


if __name__ == "__main__":
    main()