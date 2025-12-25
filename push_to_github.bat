@echo off
echo ========================================
echo Telegram Cloud Storage Manager
echo Pushing to GitHub...
echo ========================================
echo.

REM Initialize git if needed
if not exist ". git\" (
    echo Initializing git repository...
    git init
    git branch -M main
    git remote add origin https://github.com/musfiqeee/tg-cloud. git
)

REM Add all files
echo Adding files...
git add .

REM Commit
echo. 
set /p commit_msg="Enter commit message (or press Enter for default): "
if "%commit_msg%"=="" set commit_msg=Initial project setup with bot and GUI

echo. 
echo Committing with message:  %commit_msg%
git commit -m "%commit_msg%"

REM Push
echo. 
echo Pushing to GitHub...
git push -u origin main

echo.
echo ========================================
echo Done! Check your repository at: 
echo https://github.com/musfiqeee/tg-cloud
echo ========================================
pause