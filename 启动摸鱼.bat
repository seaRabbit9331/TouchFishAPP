@echo off
cd /d "%~dp0"
where pythonw >nul 2>nul
if %errorlevel%==0 (
    start "" pythonw "%~dp0moyu_disc.py"
) else (
    start "" python "%~dp0moyu_disc.py"
)
