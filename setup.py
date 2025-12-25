"""Setup configuration for the package"""
from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="tg-cloud",
    version="1.0.0",
    author="musfiqeee",
    description="Telegram-based cloud storage manager for photos and videos",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/musfiqeee/tg-cloud",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: End Users/Desktop",
        "Topic :: Communications :: Chat",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    python_requires=">=3.9",
    install_requires=[
        "python-telegram-bot[all]==20.7",
        "sqlalchemy==2.0.23",
        "python-dotenv==1.0.0",
        "alembic==1.13.1",
        "python-dateutil==2.8.2",
        "aiosqlite==0.19.0",
    ],
    extras_require={
        "dev": [
            "pytest==7.4.3",
            "pytest-asyncio==0.21.1",
            "black==23.12.1",
            "flake8==7.0.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "tg-cloud=main:main",
        ],
    },
)