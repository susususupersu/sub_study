@echo off
setlocal
cd /d "%~dp0.."

set "PYTHON_EXE=%~1"
if not defined PYTHON_EXE (
  where py.exe >nul 2>&1
  if not errorlevel 1 (
    for /f "delims=" %%P in ('py -3.13 -c "import sys; print(sys.executable)" 2^>nul') do set "PYTHON_EXE=%%P"
  )
)
if not defined PYTHON_EXE goto missing_python

"%PYTHON_EXE%" -c "import sys; raise SystemExit(sys.version_info[:3] != (3,13,8))"
if errorlevel 1 goto wrong_python

if exist ".venv\Scripts\python.exe" (
  .venv\Scripts\python.exe -c "import sys; raise SystemExit(sys.version_info[:3] != (3,13,8))"
  if errorlevel 1 goto invalid_venv
) else (
  if exist ".venv" goto invalid_venv
  "%PYTHON_EXE%" -m venv .venv
  if errorlevel 1 goto setup_failed
)

.venv\Scripts\python.exe -m pip install -r requirements.txt
if errorlevel 1 goto setup_failed
.venv\Scripts\python.exe scripts\check_environment.py
if errorlevel 1 goto setup_failed

echo Setup complete. Select .venv in VS Code.
exit /b 0

:missing_python
echo Python 3.13.8 was not found. Install it first, then run this script again.
exit /b 1

:wrong_python
echo The selected interpreter is not Python 3.13.8. No files were changed.
exit /b 1

:invalid_venv
echo Existing .venv is not Python 3.13.8 or is incomplete.
echo It was not deleted or overwritten. Preserve it and resolve it manually.
exit /b 1

:setup_failed
echo Setup failed. Review the error above. Existing files were not deleted.
exit /b 1
