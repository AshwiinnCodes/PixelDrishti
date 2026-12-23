@echo off
setlocal
cd /d "%~dp0"
title PixelDrishti
where python >nul 2>&1
if errorlevel 1 (
    where py >nul 2>&1
    if errorlevel 1 (
        echo Python is not installed or is not on PATH.
        echo Install Python 3 from python.org and try again.
        pause
        exit /b 1
    )
    set "PY=py -3"
) else (
    set "PY=python"
)
%PY% -c "import numpy, PIL" >nul 2>&1
if errorlevel 1 (
    echo Installing PixelDrishti dependencies...
    %PY% -m pip install -r requirements.txt
    if errorlevel 1 (
        echo Dependency installation failed.
        pause
        exit /b 1
    )
)
%PY% main.py
if errorlevel 1 (
    echo PixelDrishti could not start. See error above.
    pause
    exit /b 1
)
endlocal
