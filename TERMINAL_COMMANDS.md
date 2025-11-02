# Quick Terminal Commands to Upload to GitHub

Copy and paste these commands **ONE BY ONE** in your terminal.

---

## 🎯 Quick Upload (Copy-Paste Ready)

### Step 1: Navigate to Project Directory

```bash
cd "/Users/madhakvivek/Documents/Python Project"
```

---

### Step 2: Initialize Git (if not already done)

```bash
git init
```

---

### Step 3: Check What Files Will Be Added

```bash
git status
```

**Verify these are NOT showing:**
- ❌ `venv/` folder
- ❌ `*.db` files  
- ❌ `__pycache__/` folders

If they ARE showing, make sure `.gitignore` exists (it should already be there).

---

### Step 4: Add All Project Files

```bash
git add .
```

---

### Step 5: Create First Commit

```bash
git commit -m "Initial commit: JobConnect - Full-stack job board application"
```

---

### Step 6: Create Repository on GitHub FIRST

**Before running next commands:**

1. Go to: https://github.com/new
2. Repository name: `jobconnect` (or your preferred name)
3. Description: `Full-stack job board application with Flask`
4. Choose Public or Private
5. **⚠️ IMPORTANT: DO NOT check** "Initialize with README"
6. Click **"Create repository"**

---

### Step 7: Add GitHub Remote

**Replace `YOUR_USERNAME` with your GitHub username:**

```bash
git remote add origin https://github.com/YOUR_USERNAME/jobconnect.git
```

**Example:**
```bash
git remote add origin https://github.com/johnsmith/jobconnect.git
```

---

### Step 8: Rename Branch to Main

```bash
git branch -M main
```

---

### Step 9: Push to GitHub

```bash
git push -u origin main
```

**You'll be asked for:**
- Username: Your GitHub username
- Password: **Use Personal Access Token** (not your GitHub password)

**To create Personal Access Token:**
1. GitHub → Settings → Developer settings → Personal access tokens → Tokens (classic)
2. Generate new token → Select `repo` scope
3. Copy token and use as password

---

### Step 10: Verify Upload

```bash
git remote -v
```

Then check your repository on GitHub - all files should be there!

---

## ✅ Done!

Your project is now on GitHub!

---

## 🔄 For Future Updates

After making code changes:

```bash
git add .
git commit -m "Description of changes"
git push origin main
```

---

## 🛠️ Troubleshooting

### If "remote origin already exists" error:
```bash
git remote remove origin
git remote add origin https://github.com/YOUR_USERNAME/jobconnect.git
```

### If "authentication failed":
- Use Personal Access Token, not password
- Or set up SSH keys

### If upload is slow:
- Normal for first upload (all files)
- Make sure `venv/` is in `.gitignore`

### To check repository size:
```bash
git ls-files | xargs du -ch | tail -1
```

