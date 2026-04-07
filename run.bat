@echo off
python main.py
if errorlevel 1 (
    echo.
    echo Virhe: Python ei loydy!
    echo.
    echo Lataa Python osoitteesta: https://www.python.org/downloads/
    echo Valitse "Add Python to PATH" asennuksen aikana.
    echo.
    pause
)
