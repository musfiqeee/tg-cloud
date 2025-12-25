"""
Telegram Cloud Storage Manager
Main entry point for the bot
"""
import logging
from src.bot import main

if __name__ == "__main__":
    logging.basicConfig(
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        level=logging.INFO
    )
    main()