# Fix Git Remote and Push Issues

## Problem:
- You're in the wrong directory (home directory instead of project)
- Remote points to wrong repository (city-dine instead of IntelliMeal)

## Solution:

### Step 1: Navigate to Project Directory

```bash
cd C:/Users/vijay/IntelliMeal
```

### Step 2: Check Current Remote

```bash
git remote -v
```

### Step 3: Remove Wrong Remote

```bash
git remote remove origin
```

### Step 4: Add Correct Remote

```bash
git remote add origin https://github.com/Vijayleo46/IntelliMeal.git
```

### Step 5: Check Status

```bash
git status
```

### Step 6: Push (Choose One Option)

**Option A: If you want to overwrite remote (if it's empty or wrong):**
```bash
git push -u origin main --force
```

**Option B: If you want to merge with remote (safer):**
```bash
git pull origin main --allow-unrelated-histories
git push -u origin main
```

## Complete Commands (Copy & Paste):

```bash
# Navigate to project
cd C:/Users/vijay/IntelliMeal

# Remove wrong remote
git remote remove origin

# Add correct remote
git remote add origin https://github.com/Vijayleo46/IntelliMeal.git

# Verify remote
git remote -v

# Add and commit (if needed)
git add .
git commit -m "IntelliMeal MVP - Production Ready"

# Push (force if remote is empty/wrong)
git push -u origin main --force
```

