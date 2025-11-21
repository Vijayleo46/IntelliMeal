# IntelliMeal - Quick Start Script (PowerShell)

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  IntelliMeal - Quick Start Script" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Check if virtual environment exists
if (-not (Test-Path "venv")) {
    Write-Host "Creating virtual environment..." -ForegroundColor Yellow
    python -m venv venv
    Write-Host ""
}

# Activate virtual environment
Write-Host "Activating virtual environment..." -ForegroundColor Yellow
& "venv\Scripts\Activate.ps1"

# Check if requirements are installed
Write-Host ""
Write-Host "Checking dependencies..." -ForegroundColor Yellow
$djangoInstalled = pip show django 2>$null
if (-not $djangoInstalled) {
    Write-Host "Installing dependencies..." -ForegroundColor Yellow
    pip install -r requirements.txt
    Write-Host ""
} else {
    Write-Host "Dependencies already installed." -ForegroundColor Green
    Write-Host ""
}

# Run migrations
Write-Host "Running database migrations..." -ForegroundColor Yellow
python manage.py makemigrations --noinput
python manage.py migrate --noinput
Write-Host ""

# Start server
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Starting development server..." -ForegroundColor Green
Write-Host "  Open http://localhost:8000 in your browser" -ForegroundColor Green
Write-Host "  Press CTRL+C to stop the server" -ForegroundColor Yellow
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
python manage.py runserver

