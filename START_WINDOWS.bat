@echo off
setlocal
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
  where py >nul 2>&1
  if not errorlevel 1 (
    py -3 -m venv .venv
  ) else (
    python -m venv .venv
  )
)
if not exist ".venv\Scripts\python.exe" (
  echo Python is required. Install Python 3.11 or later from python.org.
  pause
  exit /b 1
)
".venv\Scripts\python.exe" -m pip install -r requirements.txt
if errorlevel 1 (
 echo Dependency installation failed. Check internet access.
 pause
 exit /b 1
)
echo.
echo Opening MoveProof local API demo at http://127.0.0.1:8000
start "" "http://127.0.0.1:8000/"
".venv\Scripts\python.exe" -m uvicorn main:app --host 127.0.0.1 --port 8000
echo Server stopped.
pause
