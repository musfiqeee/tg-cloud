# 📦 Telegram Cloud Storage Manager

A powerful Telegram bot that transforms Telegram into your personal cloud storage manager for photos and videos.

## ✨ Features

- 📤 **Upload & Store**: Upload photos and videos directly to Telegram's cloud
- 📁 **Smart Organization**: Create folders and organize your files
- 🏷️ **Tagging System**: Add tags and descriptions to your files
- 🔍 **Powerful Search**: Search by filename, tags, dates, or descriptions
- 📚 **Album Management**: Create and manage photo/video albums
- 📥 **Easy Download**: Download individual files or entire folders
- 🔐 **Secure**:  User authentication with per-user data isolation
- ⚡ **Fast**:  Leverages Telegram's fast CDN infrastructure

## 🚀 Quick Start

### Prerequisites

- Python 3.9 or higher
- A Telegram account
- A Telegram Bot Token (get it from [@BotFather](https://t.me/botfather))

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/musfiqeee/tg-cloud.git
cd tg-cloud
```

2. **Create a virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Set up environment variables**
```bash
cp .env.example . env
```

Edit `.env` and add your Telegram bot token: 
```env
TELEGRAM_BOT_TOKEN=your_actual_bot_token_here
```

5. **Initialize the database**
```bash
python -c "from src.database. db import init_db; import asyncio; asyncio.run(init_db())"
```

6. **Run the bot**
```bash
python main.py
```

## 📖 Usage

### Basic Commands

- `/start` - Start the bot and register your account
- `/help` - Show all available commands
- `/myfiles` - List all your uploaded files

### File Management

- `/upload` - Start uploading files (then send photos/videos)
- `/download <file_id>` - Download a specific file
- `/describe <file_id> <description>` - Add description to a file
- `/tag <file_id> <tag1> <tag2>` - Add tags to a file

### Folder Management

- `/newfolder <name>` - Create a new folder
- `/folders` - List all your folders
- `/moveto <file_id> <folder_name>` - Move file to a folder

### Album Management

- `/newalbum <name>` - Create a new album
- `/albums` - List all your albums
- `/addtoalbum <album_name> <file_id>` - Add file to an album
- `/viewalbum <album_name>` - View album contents

### Search

- `/search <query>` - Search files by name, tags, or description

## 🏗️ Project Structure

```
tg-cloud/
├── src/
│   ├── bot. py              # Main bot logic
│   ├── config.py           # Configuration management
│   ├── database/
│   │   ├── models.py       # Database models
│   │   └── db.py           # Database connection
│   ├── handlers/
│   │   ├── upload.py       # Upload handlers
│   │   ├── download.py     # Download handlers
│   │   ├── folder.py       # Folder management
│   │   ├── search.py       # Search functionality
│   │   ├── album.py        # Album management
│   │   └── auth.py         # Authentication
│   ├── services/
│   │   ├── file_service.py
│   │   ├── metadata_service.py
│   │   └── user_service.py
│   └── utils/
│       ├── helpers.py
│       └── validators.py
├── tests/
├── main.py                 # Entry point
├── requirements.txt
└── README.md
```

## 🔧 Configuration

Edit `.env` file to customize: 

- `TELEGRAM_BOT_TOKEN`: Your bot token from BotFather
- `DATABASE_URL`: Database connection string (default: SQLite)
- `MAX_FILE_SIZE_MB`: Maximum file size in MB (default: 50)
- `ALLOWED_IMAGE_TYPES`: Comma-separated image extensions
- `ALLOWED_VIDEO_TYPES`: Comma-separated video extensions

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request. 

## 📝 License

This project is licensed under the MIT License. 

## 🙏 Acknowledgments

- Built with [python-telegram-bot](https://github.com/python-telegram-bot/python-telegram-bot)
- Database management with [SQLAlchemy](https://www.sqlalchemy.org/)

## 📧 Contact

For questions or support, please open an issue on GitHub. 
```