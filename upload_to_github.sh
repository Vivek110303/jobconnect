#!/bin/bash

# JobConnect - GitHub Upload Script
# This script helps you upload the project to GitHub

echo "════════════════════════════════════════════════════════════"
echo "  JobConnect - GitHub Upload Helper"
echo "════════════════════════════════════════════════════════════"
echo ""

# Check if git is installed
if ! command -v git &> /dev/null; then
    echo "❌ Git is not installed!"
    echo "Please install Git from: https://git-scm.com/downloads"
    exit 1
fi

echo "✅ Git is installed"
echo ""

# Check if we're in the right directory
if [ ! -f "app.py" ]; then
    echo "❌ Error: app.py not found!"
    echo "Please run this script from the project root directory"
    exit 1
fi

echo "✅ Project directory found"
echo ""

# Check if git is initialized
if [ -d ".git" ]; then
    echo "✅ Git repository already initialized"
else
    echo "📦 Initializing Git repository..."
    git init
    echo "✅ Git initialized"
fi

echo ""

# Check what files will be added
echo "📋 Checking files to be uploaded..."
echo ""
git status --short

echo ""
echo "⚠️  IMPORTANT: Make sure these are NOT included:"
echo "   - venv/ folder"
echo "   - *.db files (database)"
echo "   - __pycache__/ folders"
echo ""
read -p "Continue? (y/n): " -n 1 -r
echo ""

if [[ ! $REPLY =~ ^[Yy]$ ]]; then
    echo "Cancelled."
    exit 1
fi

# Add files
echo ""
echo "📤 Adding files to Git..."
git add .
echo "✅ Files added"

# Get commit message
echo ""
read -p "Enter commit message (or press Enter for default): " COMMIT_MSG
if [ -z "$COMMIT_MSG" ]; then
    COMMIT_MSG="Initial commit: JobConnect job board application"
fi

# Commit
echo ""
echo "💾 Creating commit..."
git commit -m "$COMMIT_MSG"
echo "✅ Commit created"

# Get GitHub repository URL
echo ""
echo "════════════════════════════════════════════════════════════"
echo "  Next Steps:"
echo "════════════════════════════════════════════════════════════"
echo ""
echo "1. Go to https://github.com and create a new repository"
echo "2. DO NOT initialize with README (we already have files)"
echo "3. Copy the repository URL"
echo ""
read -p "Enter your GitHub repository URL: " REPO_URL

if [ -z "$REPO_URL" ]; then
    echo "❌ No URL provided. Exiting."
    exit 1
fi

# Add remote
echo ""
echo "🔗 Adding GitHub remote..."
git remote add origin "$REPO_URL" 2>/dev/null || git remote set-url origin "$REPO_URL"
echo "✅ Remote added: $REPO_URL"

# Rename branch to main
echo ""
echo "🌿 Setting up main branch..."
git branch -M main 2>/dev/null || true
echo "✅ Branch set to main"

# Push
echo ""
echo "🚀 Pushing to GitHub..."
echo "⚠️  You'll be asked for GitHub credentials"
echo ""
git push -u origin main

echo ""
echo "════════════════════════════════════════════════════════════"
echo "✅ Done! Check your repository on GitHub"
echo "════════════════════════════════════════════════════════════"

