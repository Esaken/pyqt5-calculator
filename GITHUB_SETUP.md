# GitHub Setup Instructions

Follow these commands to push your calculator project to GitHub.

## Prerequisites
- Git installed on your system
- GitHub account created
- GitHub repository created (you'll create this in step 2)

## Step-by-Step Commands

### 1. Initialize Git Repository (if not already done)
```bash
cd c:/Users/kenes/Desktop/Code/June/Calculator_Bob_builder
git init
```

### 2. Create a New Repository on GitHub
1. Go to https://github.com/new
2. Repository name: `pyqt5-calculator` (or your preferred name)
3. Description: "Professional PyQt5 Calculator with History and Memory Functions"
4. Choose Public or Private
5. **DO NOT** initialize with README, .gitignore, or license (we already have these)
6. Click "Create repository"

### 3. Add All Files to Git
```bash
git add .
```

### 4. Create Initial Commit
```bash
git commit -m "Initial commit: Professional PyQt5 Calculator with history and memory functions"
```

### 5. Add Remote Repository
Replace `YOUR_USERNAME` with your actual GitHub username:
```bash
git remote add origin https://github.com/YOUR_USERNAME/pyqt5-calculator.git
```

### 6. Push to GitHub
```bash
git branch -M main
git push -u origin main
```

## Alternative: Using SSH (if you have SSH keys set up)
```bash
git remote add origin git@github.com:YOUR_USERNAME/pyqt5-calculator.git
git branch -M main
git push -u origin main
```

## Complete Command Sequence (Copy & Paste)

After creating the repository on GitHub, run these commands in order:

```bash
# Navigate to project directory
cd c:/Users/kenes/Desktop/Code/June/Calculator_Bob_builder

# Initialize git (if needed)
git init

# Add all files
git add .

# Commit
git commit -m "Initial commit: Professional PyQt5 Calculator with history and memory functions"

# Add remote (REPLACE YOUR_USERNAME!)
git remote add origin https://github.com/YOUR_USERNAME/pyqt5-calculator.git

# Push to GitHub
git branch -M main
git push -u origin main
```

## Future Updates

After making changes to your code, use these commands to update GitHub:

```bash
# Check what files changed
git status

# Add changed files
git add .

# Commit with a message
git commit -m "Description of your changes"

# Push to GitHub
git push
```

## Troubleshooting

### If you get "remote origin already exists"
```bash
git remote remove origin
git remote add origin https://github.com/YOUR_USERNAME/pyqt5-calculator.git
```

### If you need to authenticate
GitHub may ask for your credentials. Use:
- Username: Your GitHub username
- Password: Your Personal Access Token (not your account password)

To create a Personal Access Token:
1. Go to GitHub Settings → Developer settings → Personal access tokens → Tokens (classic)
2. Generate new token
3. Select scopes: `repo` (full control of private repositories)
4. Copy the token and use it as your password

### If you get "failed to push some refs"
```bash
git pull origin main --rebase
git push origin main
```

## Files Being Pushed

Your repository will include:
- ✅ calculator.py (main application)
- ✅ requirements.txt (dependencies)
- ✅ README.md (documentation)
- ✅ .gitignore (ignore unnecessary files)
- ✅ GITHUB_SETUP.md (this file)

## What's Excluded (via .gitignore)

The following will NOT be pushed to GitHub:
- Python cache files (__pycache__, *.pyc)
- Virtual environments (venv/, env/)
- IDE settings (.vscode/, .idea/)
- OS files (.DS_Store, Thumbs.db)

## Repository Description Suggestions

When creating your GitHub repository, consider these descriptions:

**Short:**
"Professional PyQt5 Calculator with History and Memory Functions"

**Detailed:**
"A modern desktop calculator application built with PyQt5, featuring a sleek dark theme, calculation history panel, memory functions (MC, MR, M+, M-), full keyboard support, and comprehensive error handling. Perfect for everyday calculations with a professional user interface."

## Topics/Tags to Add

Add these topics to your GitHub repository for better discoverability:
- python
- pyqt5
- calculator
- desktop-app
- gui
- pyqt
- calculator-app
- memory-functions
- dark-theme

---

**Ready to push to GitHub!** 🚀