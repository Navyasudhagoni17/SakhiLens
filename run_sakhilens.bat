
@echo off
cd /d "%~dp0"

echo =====================================
echo          SakhiLens Launcher
echo =====================================
echo.

if not exist "venv\Scripts\python.exe" (
    echo ERROR: Python virtual environment not found.
    echo Please check your venv folder.
    pause
    exit /b 1
)

if not exist "model_dashboard.py" (
    echo ERROR: model_dashboard.py not found.
    pause
    exit /b 1
)

if not exist "sakhi_load_model.pkl" (
    echo ERROR: Trained model file not found.
    pause
    exit /b 1
)

if not exist "Steel_industry_data.csv" (
    echo ERROR: Dataset file not found.
    pause
    exit /b 1
)

echo Starting SakhiLens...
echo Your browser should open automatically.
echo Keep this window open while using the app.
echo.

"venv\Scripts\python.exe" -m streamlit run model_dashboard.py

echo.
echo SakhiLens has stopped.
pause
