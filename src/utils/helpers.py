"""Helper utility functions"""
from datetime import datetime
from typing import Optional


def format_file_size(size_bytes: int) -> str:
    """Format file size in human-readable format"""
    if size_bytes < 1024:
        return f"{size_bytes} B"
    elif size_bytes < 1024 * 1024:
        return f"{size_bytes / 1024:.2f} KB"
    elif size_bytes < 1024 * 1024 * 1024:
        return f"{size_bytes / (1024 * 1024):.2f} MB"
    else:
        return f"{size_bytes / (1024 * 1024 * 1024):.2f} GB"


def format_date(date: datetime) -> str:
    """Format datetime for display"""
    return date.strftime("%Y-%m-%d %H:%M")


def sanitize_filename(filename: str) -> str:
    """Sanitize filename to remove potentially harmful characters"""
    # Remove or replace dangerous characters
    dangerous_chars = ['/', '\\', '.. ', '\0']
    sanitized = filename
    
    for char in dangerous_chars: 
        sanitized = sanitized. replace(char, '_')
    
    return sanitized


def parse_tags(tag_string: str) -> list: 
    """Parse comma or space-separated tags"""
    # Split by comma or space
    tags = tag_string.replace(',', ' ').split()
    # Remove duplicates and empty strings
    return list(set(filter(None, [tag.strip().lower() for tag in tags])))


def truncate_text(text: str, max_length: int = 100) -> str:
    """Truncate text to max length with ellipsis"""
    if len(text) <= max_length:
        return text
    return text[:max_length - 3] + "..."