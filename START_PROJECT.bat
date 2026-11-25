@echo off
title AI Malicious File Detection Server
cd /d "C:\Users\rajde\Desktop\2nd Sem Projects\AI_Malicious_File_Detection"

echo ===================================================
echo   Starting AI Malicious File Detection System...
echo ===================================================

REM Kill any stale processes on port 5000
for /f "tokens=5" %%a in ('netstat -aon ^| findstr :5000') do taskkill /f /pid %%a >nul 2>&1

echo Starting Flask Server on http://127.0.0.1:5000 ...
start http://127.0.0.1:5000

REM Run using project venv
".venv\Scripts\python.exe" app.py

pause
