"""Handlers package initialization"""
from src.handlers.auth import start_command, help_command, stats_command
from src.handlers. upload import (
    handle_photo, 
    handle_video, 
    handle_document,
    describe_command,
    tag_command
)
from src.handlers.download import download_command, myfiles_command
from src.handlers. folder import newfolder_command, folders_command, moveto_command
from src.handlers. search import search_command
from src. handlers.album import (
    newalbum_command,
    albums_command,
    addtoalbum_command,
    viewalbum_command
)

__all__ = [
    'start_command',
    'help_command',
    'stats_command',
    'handle_photo',
    'handle_video',
    'handle_document',
    'describe_command',
    'tag_command',
    'download_command',
    'myfiles_command',
    'newfolder_command',
    'folders_command',
    'moveto_command',
    'search_command',
    'newalbum_command',
    'albums_command',
    'addtoalbum_command',
    'viewalbum_command',
]