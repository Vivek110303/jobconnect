# Upload Project to GitHub - Terminal Guide

## Step-by-Step Instructions for Uploading JobConnect to GitHub

---

## 📋 Prerequisites

1. **Git installed** on your system
   - Check: `git --version`
   - If not installed: Download from [git-scm.com](https://git-scm.com/downloads)

2. **GitHub account** created
   - Sign up at [github.com](https://github.com)

3. **GitHub repository** created (we'll do this in the steps)

---

## 🚀 Step-by-Step Upload Process

### Step 1: Open Terminal in Project Directory

**In VSCode:**
1. Open terminal: Press `` Ctrl+` `` (or `Cmd+` ` on Mac)
2. Make sure you're in the project directory:
   ```bash
   pwd
   ```
   Should show: `/Users/madhakvivek/Documents/Python Project`

**If not in the directory, navigate:**
```bash
cd "/Users/madhakvivek/Documents/Python Project"
```

---

### Step 2: Check Git Status

```bash
git status
```

**If you see "fatal: not a git repository":**
- You need to initialize git (go to Step 3)

**If you see file listings:**
- Git is already initialized (skip to Step 4)

---

### Step 3: Initialize Git Repository

```bash
git init
```

**Expected output:**
```
Initialized empty Git repository in /Users/madhakvivek/Documents/Python Project/.git/
```

---

### Step 4: Check Which Files Will Be Uploaded

```bash
git status
```

This shows:
- **Red files** = Not tracked (will be uploaded)
- **Green files** = Staged for commit
- Files ignored by `.gitignore` won't appear

**Important**: Make sure `jobconnect.db` and `venv/` folder are NOT tracked (they're in .gitignore)

---

### Step 5: Add Files to Staging Area

Add all files:

```bash
git add .
```

**Or add files selectively:**

```bash
# Add specific files
git add app.py
git add requirements.txt
git add README.md
git add LICENSE
git add .gitignore

# Add entire folders
git add templates/
git add static/
```

**Verify what's staged:**
```bash
git status
```
You should see files in **green** (staged for commit)

---

### Step 6: Create Initial Commit

```bash
git commit -m "Initial commit: JobConnect job board application"
```

**Or use a more descriptive message:**
```bash
git commit -m "Initial commit: Full-stack job board application with Flask

- User authentication (Candidate, Employer, Admin roles)
- Job posting and management system
- Application submission with resume upload
- Admin approval system
- Search and filter functionality
- Responsive Bootstrap UI"
```

**Expected output:**
```
[master (root-commit) abc1234] Initial commit: JobConnect job board application
 X files changed, XXX insertions(+)
```

---

### Step 7: Create GitHub Repository

**Go to GitHub:**

1. Open browser: [github.com](https://github.com)
2. Click the **"+"** icon (top right) → **"New repository"**
3. Fill in details:
   - **Repository name**: `jobconnect` (or any name you want)
   - **Description**: `Full-stack job board application built with Flask, Python, and Bootstrap`
   - **Visibility**: Choose **Public** or **Private**
   - **⚠️ DO NOT** check "Initialize with README" (we already have files)
   - **⚠️ DO NOT** add .gitignore or license (we already have them)
4. Click **"Create repository"**

**You'll see GitHub's setup instructions - DON'T follow them yet!**

---

### Step 8: Add GitHub Remote Repository

**Copy your repository URL from GitHub:**
- It looks like: `https://github.com/YOUR_USERNAME/jobconnect.git`
- Or SSH: `git@github.com:YOUR_USERNAME/jobconnect.git`

**In terminal, add the remote:**
```bash
git remote add origin https://github.com/YOUR_USERNAME/jobconnect.git
```

**Replace `YOUR_USERNAME` with your actual GitHub username!**

**Verify remote was added:**
```bash
git remote -v
```

Should show:
```
origin  https://github.com/YOUR_USERNAME/jobconnect.git (fetch)
origin  https://github.com/YOUR_USERNAME/jobconnect.git (push)
```

---

### Step 9: Rename Branch to Main (Optional, Recommended)

GitHub uses `main` instead of `master`:

```bash
git branch -M main
```

---

### Step 10: Push to GitHub

**First time push:**
```bash
git push -u origin main
```

**If you're still on master branch:**
```bash
git push -u origin master
```

---

### Step 10a: Authentication

**GitHub will ask for credentials:**

**Option 1: Personal Access Token (Recommended)**
1. GitHub will prompt for username and password
2. For password, use a **Personal Access Token**:
   - Go to: GitHub → Settings → Developer settings → Personal access tokens → Tokens (classic)
   - Generate new token → Select scopes: `repo`
   - Copy the token
   - Use token as password when prompted

**Option 2: GitHub CLI**
```bash
# Install GitHub CLI first, then:
gh auth login
```

**Option 3: SSH Key (Best for future)**
1. Generate SSH key: `ssh-keygen -t ed25519 -C "your_email@example.com"`
2. Add to GitHub: Settings → SSH and GPG keys
3. Use SSH URL: `git@github.com:YOUR_USERNAME/jobconnect.git`

---

### Step 11: Verify Upload

**Check on GitHub:**
1. Refresh your repository page
2. You should see all your files!

**Or check in terminal:**
```bash
git remote show origin
```

---

## ✅ Success! Your Project is on GitHub!

---

## 🔄 Future Updates (Pushing Changes)

After making changes to your code:

```bash
# 1. Check what changed
git status

# 2. Add changed files
git add .

# 3. Commit with message
git commit -m "Description of your changes"

# 4. Push to GitHub
git push origin main
```

---

## 🛠️ Troubleshooting

### Problem: "Repository not found"
**Solution:** 
- Check repository URL is correct
- Verify repository exists on GitHub
- Check your GitHub username

### Problem: "Authentication failed"
**Solution:**
- Use Personal Access Token instead of password
- Or set up SSH keys

### Problem: "Large files" error
**Solution:**
```bash
# Check file sizes
git ls-files | xargs ls -la | sort -k5 -rn | head

# If database is too large, ensure it's in .gitignore
# If venv is included, add to .gitignore and remove:
git rm -r --cached venv/
git commit -m "Remove venv from git"
```

### Problem: "Failed to push some refs"
**Solution:**
```bash
# Pull first, then push
git pull origin main --allow-unrelated-histories
git push origin main
```

### Problem: Upload is slow
**Solution:**
- Large files are normal for first upload
- Make sure `venv/` and `*.db` files are in `.gitignore`
- Be patient, first upload takes time

---

## 📊 Check Repository Size

Before uploading, check what's included:

```bash
# See all tracked files
git ls-files

# Calculate total size
git ls-files | xargs du -ch | tail -1
```

**Should NOT include:**
- `venv/` folder (virtual environment)
- `*.db` files (database files)
- `__pycache__/` folders
- `.DS_Store` files

**Should include:**
- `app.py`
- `requirements.txt`
- `templates/` folder
- `static/` folder (except uploads files)
- `README.md`
- `.gitignore`

---

## 🎯 Quick Command Reference

```bash
# Initialize
git init

# Add files
git add .

# Commit
git commit -m "Your commit message"

# Add remote
git remote add origin https://github.com/YOUR_USERNAME/jobconnect.git

# Push
git push -u origin main

# Check status
git status

# View remotes
git remote -v
```

---

## 📝 Example Complete Workflow

```bash
# 1. Navigate to project
cd "/Users/madhakvivek/Documents/Python Project"

# 2. Initialize git
git init

# 3. Check .gitignore is working
git status

# 4. Add all files
git add .

# 5. Commit
git commit -m "Initial commit: JobConnect job board application"

# 6. Add remote (replace YOUR_USERNAME)
git remote add origin https://github.com/YOUR_USERNAME/jobconnect.git

# 7. Push
git push -u origin main
```

---

**Need help?** Make sure:
- ✅ Git is installed
- ✅ GitHub repository is created
- ✅ You're in the correct directory
- ✅ `.gitignore` is working (excludes venv, db files)

