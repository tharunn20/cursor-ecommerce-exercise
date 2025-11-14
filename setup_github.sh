#!/bin/bash
# Script to push code to GitHub repository
# Run this after Command Line Tools are installed and GitHub repo is created

cd /Users/thx.19_/Desktop/diligent

# Initialize git if not already done
if [ ! -d .git ]; then
    git init
fi

# Add all files
git add .

# Make initial commit
git commit -m "Initial commit: Cursor e-commerce exercise solution

- Generate synthetic e-commerce data (5 CSV files)
- Ingest data into SQLite database
- SQL query joining multiple tables for reporting"

# Add remote (replace 'tharun' with your actual GitHub username)
git remote remove origin 2>/dev/null
git remote add origin https://github.com/tharun/cursor-ecommerce-exercise.git

# Push to GitHub
git branch -M main
git push -u origin main

echo "✅ Code pushed to GitHub successfully!"
echo "Repository: https://github.com/tharun/cursor-ecommerce-exercise"


