"""File upload handlers"""
import os
from telegram import Update
from telegram.ext import ContextTypes
from src.database.db import async_session_maker
from src. services.user_service import UserService
from src.services.file_service import FileService


async def handle_photo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle photo uploads"""
    user = update.effective_user
    photo = update.message.photo[-1]  # Get highest quality
    
    async with async_session_maker() as session:
        db_user = await UserService.get_or_create_user(session, user)
        
        # Create file record
        file = await FileService.create_file(
            session=session,
            user_id=db_user.id,
            telegram_file_id=photo.file_id,
            filename=f"photo_{photo.file_unique_id}.jpg",
            file_type="photo",
            file_size=photo. file_size,
            mime_type="image/jpeg"
        )
        
        await update.message. reply_text(
            f"✅ Photo uploaded successfully!\n\n"
            f"📝 File ID: {file.id}\n"
            f"💾 Size: {photo.file_size / 1024:. 2f} KB\n\n"
            f"You can now:\n"
            f"• Add description:  /describe {file.id} <text>\n"
            f"• Add tags: /tag {file.id} <tag1> <tag2>\n"
            f"• Move to folder: /moveto {file.id} <folder_name>"
        )


async def handle_video(update: Update, context:  ContextTypes.DEFAULT_TYPE):
    """Handle video uploads"""
    user = update.effective_user
    video = update.message. video
    
    async with async_session_maker() as session:
        db_user = await UserService.get_or_create_user(session, user)
        
        # Get filename
        filename = video.file_name or f"video_{video.file_unique_id}.mp4"
        
        # Create file record
        file = await FileService.create_file(
            session=session,
            user_id=db_user.id,
            telegram_file_id=video.file_id,
            filename=filename,
            file_type="video",
            file_size=video.file_size,
            mime_type=video.mime_type
        )
        
        duration_min = video.duration // 60
        duration_sec = video.duration % 60
        
        await update.message.reply_text(
            f"✅ Video uploaded successfully!\n\n"
            f"📝 File ID: {file.id}\n"
            f"📁 Name: {filename}\n"
            f"💾 Size: {video.file_size / (1024*1024):.2f} MB\n"
            f"⏱️ Duration: {duration_min}:{duration_sec: 02d}\n\n"
            f"You can now:\n"
            f"• Add description: /describe {file.id} <text>\n"
            f"• Add tags: /tag {file.id} <tag1> <tag2>\n"
            f"• Move to folder: /moveto {file.id} <folder_name>"
        )


async def handle_document(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle document uploads (videos sent as files)"""
    user = update. effective_user
    document = update.message.document
    
    # Check if it's a video file
    if document.mime_type and document.mime_type.startswith('video/'):
        async with async_session_maker() as session:
            db_user = await UserService.get_or_create_user(session, user)
            
            filename = document.file_name or f"video_{document.file_unique_id}"
            
            # Create file record
            file = await FileService. create_file(
                session=session,
                user_id=db_user.id,
                telegram_file_id=document. file_id,
                filename=filename,
                file_type="video",
                file_size=document.file_size,
                mime_type=document.mime_type
            )
            
            await update.message.reply_text(
                f"✅ Video uploaded successfully!\n\n"
                f"📝 File ID: {file.id}\n"
                f"📁 Name: {filename}\n"
                f"💾 Size: {document.file_size / (1024*1024):.2f} MB\n\n"
                f"You can now:\n"
                f"• Add description: /describe {file.id} <text>\n"
                f"• Add tags:  /tag {file.id} <tag1> <tag2>\n"
                f"• Move to folder: /moveto {file. id} <folder_name>"
            )
    else:
        await update.message.reply_text(
            "❌ Only photos and videos are supported.\n"
            "Please send image or video files."
        )


async def describe_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /describe command"""
    user = update.effective_user
    
    if not context.args or len(context.args) < 2:
        await update.message.reply_text(
            "Usage: /describe <file_id> <description>\n"
            "Example:  /describe 123 My vacation photo"
        )
        return
    
    try:
        file_id = int(context.args[0])
        description = ' '.join(context.args[1:])
        
        async with async_session_maker() as session:
            db_user = await UserService.get_user_by_telegram_id(session, user.id)
            if not db_user:
                await update.message.reply_text("Please use /start first.")
                return
            
            file = await FileService.update_file_description(
                session, file_id, db_user.id, description
            )
            
            if file:
                await update.message.reply_text(
                    f"✅ Description added to file {file_id}:\n\n\"{description}\""
                )
            else:
                await update.message.reply_text("❌ File not found.")
    
    except ValueError:
        await update.message.reply_text("❌ Invalid file ID.  Please use a number.")


async def tag_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /tag command"""
    user = update.effective_user
    
    if not context.args or len(context. args) < 2:
        await update.message.reply_text(
            "Usage: /tag <file_id> <tag1> <tag2> .. .\n"
            "Example: /tag 123 vacation beach sunset"
        )
        return
    
    try:
        file_id = int(context.args[0])
        tags = context.args[1:]
        
        async with async_session_maker() as session:
            from src.services.metadata_service import MetadataService
            
            db_user = await UserService.get_user_by_telegram_id(session, user.id)
            if not db_user:
                await update. message.reply_text("Please use /start first.")
                return
            
            success = await MetadataService.add_tags_to_file(
                session, file_id, db_user.id, tags
            )
            
            if success: 
                tags_str = ', '.join(tags)
                await update.message. reply_text(
                    f"✅ Tags added to file {file_id}:\n🏷️ {tags_str}"
                )
            else:
                await update.message.reply_text("❌ File not found.")
    
    except ValueError:
        await update.message.reply_text("❌ Invalid file ID. Please use a number.")