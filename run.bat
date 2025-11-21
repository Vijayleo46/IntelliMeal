@echo off
echo ========================================
echo   IntelliMeal - Quick Start Script
echo ========================================
echo.

REM Check if virtual environment exists
if not exist "venv\" (
    echo Creating virtual environment...
    python -m venv venv
    echo.
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Check if requirements are installed
echo.
echo Checking dependencies...
pip show django >nul 2>&1
if errorlevel 1 (
    echo Installing dependencies...
    pip install -r requirements.txt
    echo.
) else (
    echo Dependencies already installed.
    echo.
)

REM Run migrations
echo Running database migrations...
python manage.py makemigrations --noinput
python manage.py migrate --noinput
echo.

REM Start server
echo ========================================
echo   Starting development server...
echo   Open http://localhost:8000 in your browser
echo   Press CTRL+C to stop the server
echo ========================================
echo.
python manage.py runserver

