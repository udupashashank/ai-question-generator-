# GitHub Upload Guide 📤

Follow these steps to upload your AI Question Generator project to GitHub.

## Prerequisites

- Git installed on your computer ([Download Git](https://git-scm.com/downloads))
- GitHub account ([Sign up](https://github.com/signup))

## Step-by-Step Instructions

### 1. Create a New Repository on GitHub

1. Go to [GitHub](https://github.com)
2. Click the **"+"** icon in the top right
3. Select **"New repository"**
4. Fill in the details:
   - **Repository name**: `ai-question-generator` (or your preferred name)
   - **Description**: "AI-powered exam question generator using Groq API and Flask"
   - **Visibility**: Choose Public or Private
   - **DO NOT** initialize with README (we already have one)
5. Click **"Create repository"**

### 2. Prepare Your Local Repository

Open Command Prompt or Terminal in your project folder and run:

```bash
# Navigate to your project folder
cd "C:\Users\LENOVO\Documents\rag based question paper generator"

# Initialize git (if not already done)
git init

# Check git status
git status
```

### 3. Remove Sensitive Files

**IMPORTANT**: Make sure your `.env` file is NOT included!

```bash
# Verify .env is in .gitignore
type .gitignore | findstr ".env"

# If you see .env listed, you're good!
```

### 4. Stage Your Files

```bash
# Add all files (respecting .gitignore)
git add .

# Check what will be committed
git status
```

**Verify**: Make sure `.env`, `venv/`, `__pycache__/` are NOT in the list!

### 5. Create Your First Commit

```bash
git commit -m "Initial commit: AI Question Generator with Groq API integration"
```

### 6. Connect to GitHub

Replace `YOUR_USERNAME` and `YOUR_REPO_NAME` with your actual GitHub username and repository name:

```bash
# Add remote repository
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git

# Verify remote was added
git remote -v
```

### 7. Push to GitHub

```bash
# Push to main branch
git branch -M main
git push -u origin main
```

If prompted, enter your GitHub credentials:
- **Username**: Your GitHub username
- **Password**: Use a Personal Access Token (not your password)

### 8. Create a Personal Access Token (if needed)

If you don't have a token:

1. Go to GitHub → Settings → Developer settings → Personal access tokens → Tokens (classic)
2. Click "Generate new token (classic)"
3. Give it a name: "AI Question Generator"
4. Select scopes: `repo` (full control of private repositories)
5. Click "Generate token"
6. **COPY THE TOKEN** (you won't see it again!)
7. Use this token as your password when pushing

### 9. Verify Upload

1. Go to your GitHub repository URL
2. Refresh the page
3. You should see all your files!

## 🎉 Success!

Your project is now on GitHub! Share the link with others.

## Common Issues & Solutions

### Issue: "fatal: remote origin already exists"
```bash
# Remove existing remote and add again
git remote remove origin
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
```

### Issue: ".env file is being tracked"
```bash
# Remove .env from git tracking
git rm --cached backend/.env
git rm --cached .env

# Commit the removal
git commit -m "Remove .env files from tracking"
git push
```

### Issue: "Authentication failed"
- Use a Personal Access Token instead of your password
- Make sure the token has `repo` permissions

### Issue: "Large files warning"
```bash
# Check file sizes
git ls-files | xargs ls -lh

# If you have large files, add them to .gitignore
```

## Updating Your Repository

After making changes:

```bash
# Check what changed
git status

# Stage changes
git add .

# Commit with a message
git commit -m "Description of changes"

# Push to GitHub
git push
```

## Best Practices

1. **Never commit**:
   - `.env` files (API keys)
   - `venv/` folder
   - `__pycache__/` folders
   - Personal data or credentials

2. **Always commit**:
   - Source code
   - README.md
   - requirements.txt
   - .gitignore
   - LICENSE

3. **Write clear commit messages**:
   - ✅ "Add PDF upload functionality"
   - ✅ "Fix table formatting bug"
   - ❌ "Update"
   - ❌ "Changes"

4. **Update README.md**:
   - Keep it current with features
   - Add screenshots if possible
   - Update installation instructions

## Adding Screenshots

To make your README more attractive:

1. Take screenshots of your application
2. Create a `screenshots` folder
3. Add images to the folder
4. Reference in README.md:
   ```markdown
   ![Screenshot](screenshots/main-interface.png)
   ```

## Next Steps

- Add a demo GIF showing the application in action
- Create GitHub Issues for bugs or feature requests
- Set up GitHub Actions for CI/CD (optional)
- Add badges to README (build status, version, etc.)
- Create a CONTRIBUTING.md file for contributors

---

**Need Help?**
- [GitHub Documentation](https://docs.github.com)
- [Git Basics](https://git-scm.com/book/en/v2/Getting-Started-Git-Basics)
- [GitHub Desktop](https://desktop.github.com/) - GUI alternative to command line
