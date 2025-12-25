"""
Telegram Cloud Storage Manager - GUI Version
Entry point for the Windows GUI application
"""
import tkinter as tk
from tkinter import messagebox
import sys
import logging

# Configure logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO,
    handlers=[
        logging. FileHandler('tg_cloud_gui.log'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)

try:
    from gui. main_window import TelegramCloudGUI
    from src.config import config
except ImportError as e:
    print(f"Error importing modules: {e}")
    print("Make sure all dependencies are installed:  pip install -r requirements.txt")
    sys.exit(1)


def main():
    """Main entry point for GUI application"""
    try:
        # Validate configuration
        if not config. TELEGRAM_BOT_TOKEN: 
            root = tk.Tk()
            root.withdraw()
            messagebox.showerror(
                "Configuration Error",
                "TELEGRAM_BOT_TOKEN not found in . env file!\n\n"
                "Please:\n"
                "1. Copy .env.example to .env\n"
                "2. Add your bot token from @BotFather\n"
                "3. Restart the application"
            )
            return
        
        # Create main window
        root = tk. Tk()
        app = TelegramCloudGUI(root)
        
        # Start the GUI event loop
        logger.info("Starting Telegram Cloud Storage GUI...")
        root.mainloop()
        
    except Exception as e: 
        logger.error(f"Fatal error: {e}", exc_info=True)
        root = tk.Tk()
        root.withdraw()
        messagebox. showerror("Fatal Error", f"An error occurred:\n\n{str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()