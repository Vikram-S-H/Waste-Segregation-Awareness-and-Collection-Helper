@echo off
title Waste Helper - Administrator Desktop Console
echo ========================================================
echo   Launching Waste Helper Secure Administrator Console
echo   Access Mode: VS Code / Local Desktop Console Only
echo ========================================================
.venv\Scripts\python.exe admin_desktop.py
if errorlevel 1 (
    python admin_desktop.py
)
pause
