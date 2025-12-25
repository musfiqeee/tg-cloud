"""Database models for the Telegram Cloud Storage"""
from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, BigInteger, Table, Text
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()

# Association table for file tags (many-to-many)
file_tags = Table(
    'file_tags',
    Base. metadata,
    Column('file_id', Integer, ForeignKey('files.id', ondelete='CASCADE')),
    Column('tag_id', Integer, ForeignKey('tags.id', ondelete='CASCADE'))
)

# Association table for album files (many-to-many)
album_files = Table(
    'album_files',
    Base.metadata,
    Column('album_id', Integer, ForeignKey('albums.id', ondelete='CASCADE')),
    Column('file_id', Integer, ForeignKey('files.id', ondelete='CASCADE'))
)


class User(Base):
    """User model"""
    __tablename__ = 'users'
    
    id = Column(Integer, primary_key=True)
    telegram_user_id = Column(BigInteger, unique=True, nullable=False, index=True)
    username = Column(String(255))
    first_name = Column(String(255))
    last_name = Column(String(255))
    created_at = Column(DateTime, default=datetime.utcnow)
    last_active = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    files = relationship("File", back_populates="user", cascade="all, delete-orphan")
    folders = relationship("Folder", back_populates="user", cascade="all, delete-orphan")
    albums = relationship("Album", back_populates="user", cascade="all, delete-orphan")


class File(Base):
    """File model for storing photos and videos"""
    __tablename__ = 'files'
    
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('users.id', ondelete='CASCADE'), nullable=False, index=True)
    telegram_file_id = Column(String(255), nullable=False)
    filename = Column(String(500), nullable=False)
    file_type = Column(String(50), nullable=False)  # 'photo' or 'video'
    file_size = Column(BigInteger)  # in bytes
    mime_type = Column(String(100))
    description = Column(Text)
    uploaded_at = Column(DateTime, default=datetime.utcnow, index=True)
    folder_id = Column(Integer, ForeignKey('folders.id', ondelete='SET NULL'), index=True)
    
    # Relationships
    user = relationship("User", back_populates="files")
    folder = relationship("Folder", back_populates="files")
    tags = relationship("Tag", secondary=file_tags, back_populates="files")
    albums = relationship("Album", secondary=album_files, back_populates="files")


class Tag(Base):
    """Tag model for categorizing files"""
    __tablename__ = 'tags'
    
    id = Column(Integer, primary_key=True)
    name = Column(String(100), unique=True, nullable=False, index=True)
    
    # Relationships
    files = relationship("File", secondary=file_tags, back_populates="tags")


class Folder(Base):
    """Folder model for organizing files"""
    __tablename__ = 'folders'
    
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('users.id', ondelete='CASCADE'), nullable=False, index=True)
    name = Column(String(255), nullable=False)
    parent_folder_id = Column(Integer, ForeignKey('folders.id', ondelete='CASCADE'), index=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    user = relationship("User", back_populates="folders")
    files = relationship("File", back_populates="folder")
    parent_folder = relationship("Folder", remote_side=[id], backref="subfolders")


class Album(Base):
    """Album model for collections of photos/videos"""
    __tablename__ = 'albums'
    
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('users.id', ondelete='CASCADE'), nullable=False, index=True)
    name = Column(String(255), nullable=False)
    description = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    user = relationship("User", back_populates="albums")
    files = relationship("File", secondary=album_files, back_populates="albums")