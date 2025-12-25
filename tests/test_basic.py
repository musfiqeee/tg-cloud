"""Basic tests for the application"""
import pytest
from src.config import Config
from src.utils.helpers import format_file_size, parse_tags
from src.utils.validators import validate_folder_name, validate_tag


def test_format_file_size():
    """Test file size formatting"""
    assert format_file_size(500) == "500 B"
    assert format_file_size(1500) == "1.46 KB"
    assert format_file_size(1500000) == "1.43 MB"


def test_parse_tags():
    """Test tag parsing"""
    assert set(parse_tags("vacation beach sunset")) == {"vacation", "beach", "sunset"}
    assert set(parse_tags("vacation,beach,sunset")) == {"vacation", "beach", "sunset"}
    assert set(parse_tags("vacation beach beach")) == {"vacation", "beach"}


def test_validate_folder_name():
    """Test folder name validation"""
    valid, error = validate_folder_name("My Folder")
    assert valid is True
    assert error is None
    
    valid, error = validate_folder_name("")
    assert valid is False
    
    valid, error = validate_folder_name("Invalid/Folder")
    assert valid is False


def test_validate_tag():
    """Test tag validation"""
    valid, error = validate_tag("vacation")
    assert valid is True
    assert error is None
    
    valid, error = validate_tag("vacation-2024")
    assert valid is True
    
    valid, error = validate_tag("invalid tag!")
    assert valid is False


def test_config_has_required_fields():
    """Test configuration has required fields"""
    assert hasattr(Config, 'TELEGRAM_BOT_TOKEN')
    assert hasattr(Config, 'DATABASE_URL')
    assert hasattr(Config, 'MAX_FILE_SIZE_MB')