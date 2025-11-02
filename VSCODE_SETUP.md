# Step-by-Step Guide: Running JobConnect in VSCode

## Prerequisites Check
✅ Make sure you have Python installed (Python 3.7 or higher)
- Open terminal in VSCode and type: `python --version` or `python3 --version`
- If not installed, download from [python.org](https://www.python.org/downloads/)

---

## Step 1: Open Project in VSCode

1. **Open VSCode** (Visual Studio Code)

2. **Open the Project Folder:**
   - Click `File` → `Open Folder...` (or press `Cmd+O` on Mac / `Ctrl+O` on Windows)
   - Navigate to: `/Users/madhakvivek/Documents/Python Project`
   - Click "Select Folder" or "Open"

3. **Verify the project is open:**
   - You should see files like `app.py`, `requirements.txt`, `templates/`, `static/` in the left sidebar (Explorer)

---

## Step 2: Open Integrated Terminal in VSCode

1. **Open Terminal:**
   - Method 1: Click `Terminal` → `New Terminal` from the top menu
   - Method 2: Press `` Ctrl+` `` (backtick key) on Windows/Linux or `` Cmd+` `` on Mac
   - Method 3: Press `Ctrl+Shift+` `` (backtick) if the above doesn't work

2. **Verify you're in the correct directory:**
   - The terminal should show: `/Users/madhakvivek/Documents/Python Project`
   - If not, type: `cd "/Users/madhakvivek/Documents/Python Project"`

---

## Step 3: Create Virtual Environment

**Why?** Virtual environments keep project dependencies isolated from other Python projects.

1. **Create virtual environment:**
   ```bash
   python3 -m venv venv
   ```
   (On Windows, you might use `python` instead of `python3`)

2. **Wait for it to complete** (this may take 30-60 seconds)

3. **Activate virtual environment:**
   
   **On macOS/Linux:**
   ```bash
   source venv/bin/activate
   ```
   
   **On Windows:**
   ```bash
   venv\Scripts\activate
   ```

4. **Verify activation:**
   - You should see `(venv)` at the beginning of your terminal prompt
   - Example: `(venv) username@computer Python Project %`

---

## Step 4: Install Dependencies

1. **Install required packages:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Wait for installation to complete** (this may take 1-2 minutes)

3. **Verify installation:**
   ```bash
   pip list
   ```
   You should see packages like: Flask, Flask-SQLAlchemy, Flask-Login, Werkzeug

---

## Step 5: Run the Application

1. **Start the Flask server:**
   ```bash
   python app.py
   ```
   (or `python3 app.py` if `python` doesn't work)

2. **Look for this output:**
   ```
   * Running on http://127.0.0.1:5000
   * Running on http://localhost:5000
   ```
   Also, you should see: `Default admin created: admin@jobconnect.com / admin123`

3. **Keep this terminal window open** - the server is now running!

---

## Step 6: Access the Application

1. **Open your web browser** (Chrome, Firefox, Safari, Edge)

2. **Go to:**
   ```
   http://localhost:5000
   ```
   or
   ```
   http://127.0.0.1:5000
   ```

3. **You should see the JobConnect homepage!** 🎉

---

## Step 7: Test the Application

### Test Admin Login:
1. Click **"Login"** in the top navigation
2. Use these credentials:
   - **Email:** `admin@jobconnect.com`
   - **Password:** `admin123`
3. Click "Login"
4. You should be redirected to the Admin Dashboard

### Test Registration:
1. Click **"Register"**
2. Create a test candidate:
   - Name: `John Doe`
   - Email: `john@example.com`
   - Password: `password123`
   - Role: Select **"Job Seeker / Candidate"**
3. Click "Register"
4. You'll be redirected to login

### Create an Employer Account:
1. Register with:
   - Email: `company@example.com`
   - Password: `password123`
   - Role: Select **"Employer / Company"**

---

## Troubleshooting

### Problem: "python: command not found"
**Solution:** Try `python3` instead of `python`

### Problem: "pip: command not found"
**Solution:** 
```bash
python3 -m pip install -r requirements.txt
```

### Problem: Port 5000 already in use
**Solution:** Edit `app.py`, change the last line to:
```python
app.run(debug=True, port=5001)
```
Then access at `http://localhost:5001`

### Problem: Import errors when running
**Solution:** 
1. Make sure virtual environment is activated (`(venv)` should appear)
2. Reinstall dependencies: `pip install -r requirements.txt`

### Problem: "ModuleNotFoundError"
**Solution:** Make sure you're in the virtual environment:
```bash
source venv/bin/activate  # macOS/Linux
# or
venv\Scripts\activate  # Windows
```

---

## Stopping the Server

1. **Go back to the terminal in VSCode**
2. **Press `Ctrl+C`** (or `Cmd+C` on Mac)
3. Server will stop

---

## Running Again Later

1. Open VSCode and the project folder
2. Open terminal (`` Ctrl+` ``)
3. Activate virtual environment:
   ```bash
   source venv/bin/activate  # macOS/Linux
   # or
   venv\Scripts\activate  # Windows
   ```
4. Run: `python app.py`
5. Open browser to `http://localhost:5000`

---

## Quick Reference Commands

```bash
# Navigate to project
cd "/Users/madhakvivek/Documents/Python Project"

# Activate virtual environment
source venv/bin/activate        # macOS/Linux
venv\Scripts\activate           # Windows

# Install dependencies
pip install -r requirements.txt

# Run application
python app.py

# Stop server
Ctrl+C
```

---

## Next Steps After Running

1. ✅ Login as admin and approve job postings
2. ✅ Create employer account and post jobs
3. ✅ Create candidate account and apply for jobs
4. ✅ Explore all the features!

---

**Need Help?** Check the `README.md` and `SETUP.md` files for more information.

