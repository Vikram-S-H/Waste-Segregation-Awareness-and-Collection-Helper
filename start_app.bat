@echo off
title Waste Segregation Helper - Web App
echo ===================================================
echo   Waste Segregation Awareness & Collection Helper
echo ===================================================
if exist ".venv\Scripts\python.exe" (
    .venv\Scripts\python.exe app.py
) else (
    python app.py
)
pause
