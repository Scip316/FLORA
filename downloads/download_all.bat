@echo off
setlocal
set "FLORA_ROOT=%~dp0.."
if exist "%FLORA_ROOT%\.venv\Scripts\python.exe" (
    set "FLORA_PYTHON=%FLORA_ROOT%\.venv\Scripts\python.exe"
) else (
    where python >nul 2>nul
    if errorlevel 1 (
        echo Python was not found. Install the project Python requirements first.
        exit /b 1
    )
    set "FLORA_PYTHON=python"
)
"%FLORA_PYTHON%" -B "%~dp0download.py" all %*
set "FLORA_DOWNLOAD_EXIT=%ERRORLEVEL%"
if /i "%~1"=="--dry-run" exit /b %FLORA_DOWNLOAD_EXIT%
"%FLORA_PYTHON%" -B "%~dp0dataset_inventory.py"
set "FLORA_INVENTORY_EXIT=%ERRORLEVEL%"
if not "%FLORA_DOWNLOAD_EXIT%"=="0" exit /b %FLORA_DOWNLOAD_EXIT%
exit /b %FLORA_INVENTORY_EXIT%
