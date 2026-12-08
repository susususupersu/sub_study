@echo off
setlocal
cd /d "%~dp0.."
py -3.12 -c "import sys" >nul 2>&1
if not errorlevel 1 (
  py -3.12 -m venv .venv
) else (
  python -c "import sys; assert sys.version_info[:2] == (3,12)" || goto :fail
  python -m venv .venv
)
if errorlevel 1 goto :fail
.venv\Scripts\python.exe -m pip install -r requirements.txt || goto :fail
.venv\Scripts\python.exe -m pip check || goto :fail
.venv\Scripts\python.exe scripts\check_environment.py || goto :fail
echo Setup complete. Select .venv in VS Code.
exit /b 0
:fail
echo Setup failed. Check Python 3.12 and docs/guides/setup.md.
exit /b 1

