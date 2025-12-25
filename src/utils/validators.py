"""Input validation utilities"""
import re
from typing import Optional


def validate_folder_name(name: str) -> tuple[bool, Optional[str]]:
    """Validate folder name
    
    Returns:
        tuple: (is_valid, error_message)
    """
    if not name or not name.strip():
        return False, "Folder name cannot be empty"
    
    if len(name) > 255:
        return False, "Folder name is too long (max 255 characters)"
    
    # Check for invalid characters
    invalid_chars = ['/', '\\', '\0', '<', '>', ':', '"', '|', '?', '*']
    for char in invalid_chars:
        if char in name: 
            return False, f"Folder name cannot contain '{char}'"
    
    return True, None


def validate_album_name(name: str) -> tuple[bool, Optional[str]]:
    """Validate album name
    
    Returns:
        tuple: (is_valid, error_message)
    """
    # Same validation as folder name
    return validate_folder_name(name)


def validate_tag(tag: str) -> tuple[bool, Optional[str]]: 
    """Validate tag name
    
    Returns:
        tuple: (is_valid, error_message)
    """
    if not tag or not tag.strip():
        return False, "Tag cannot be empty"
    
    if len(tag) > 50:
        return False, "Tag is too long (max 50 characters)"
    
    # Tags should be alphanumeric with hyphens and underscores
    if not re.match(r'^[a-zA-Z0-9_-]+$', tag):
        return False, "Tag can only contain letters, numbers, hyphens, and underscores"
    
    return True, None


def validate_description(description: str) -> tuple[bool, Optional[str]]: 
    """Validate file description
    
    Returns: 
        tuple: (is_valid, error_message)
    """
    if len(description) > 1000:
        return False, "Description is too long (max 1000 characters)"
    
    return True, None


def validate_file_id(file_id_str: str) -> tuple[bool, Optional[int], Optional[str]]:
    """Validate and parse file ID
    
    Returns:
        tuple: (is_valid, file_id, error_message)
    """
    try:
        file_id = int(file_id_str)
        if file_id <= 0:
            return False, None, "File ID must be positive"
        return True, file_id, None
    except ValueError:
        return False, None, "Invalid file ID format"