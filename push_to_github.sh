#!/bin/bash

echo "========================================"
echo "Telegram Cloud Storage Manager"
echo "Pushing to GitHub..."
echo "========================================"
echo

# Initialize git if needed
if [ ! -d ".git" ]; then
    echo "Initializing git repository..."
    git init
    git branch -M main
    git remote add origin https://github.com/musfiqeee/tg-cloud.git
fi

# Add all files
echo "Adding files..."
git add .

# Commit
echo
read -p "Enter commit message (or press Enter for default): " commit_msg
if [ -z "$commit_msg" ]; then
    commit_msg="Initial project setup with bot and GUI"
fi

echo
echo "Committing with message: $commit_msg"
git commit -m "$commit_msg"

# Push
echo
echo "Pushing to GitHub..."
git push -u origin main

echo
echo "========================================"
echo "Done! Check your repository at:"
echo "https://github.com/musfiqeee/tg-cloud"
echo "========================================"