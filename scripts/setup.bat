@echo off
setlocal EnableExtensions DisableDelayedExpansion
cd /d "%~dp0.."
set "PYTHON_EXE="
if not "%~1"=="" (
  call :choose "%~1"
  if not defined PYTHON_EXE goto :missing_python
)
if exist ".venv\Scripts\python.exe" goto :validate_venv
if exist ".venv" goto :invalid_venv
if defined PYTHON_EXE goto :create_venv

rem Prefer Python 3.12, then 3.13; never install or change PATH automatically.
rem Detect uv-managed interpreters without downloading or installing anything.
if exist "%USERPROFILE%\.local\bin\uv.exe" (
  for /f "delims=" %%P in ('"%USERPROFILE%\.local\bin\uv.exe" python find 3.12 2^>nul') do call :choose "%%P"
)
if not defined PYTHON_EXE (
  if exist "%USERPROFILE%\.local\bin\uv.exe" (
    for /f "delims=" %%P in ('"%USERPROFILE%\.local\bin\uv.exe" python find 3.13 2^>nul') do call :choose "%%P"
  )
)
if not defined PYTHON_EXE (
  where uv.exe >nul 2>&1
  if not errorlevel 1 (
    for /f "delims=" %%P in ('uv python find 3.12 2^>nul') do call :choose "%%P"
  )
)
if not defined PYTHON_EXE (
  where uv.exe >nul 2>&1
  if not errorlevel 1 (
    for /f "delims=" %%P in ('uv python find 3.13 2^>nul') do call :choose "%%P"
  )
)
if defined PYTHON_EXE goto :create_venv
where py.exe >nul 2>&1
if not errorlevel 1 (
  for /f "delims=" %%P in ('py -3.12 -c "import sys; print(sys.executable)" 2^>nul') do call :choose "%%P"
)
if not defined PYTHON_EXE (
  where py.exe >nul 2>&1
  if not errorlevel 1 (
    for /f "delims=" %%P in ('py -3.13 -c "import sys; print(sys.executable)" 2^>nul') do call :choose "%%P"
  )
)
if not defined PYTHON_EXE (
  for %%P in ("%LOCALAPPDATA%\Programs\Python\Python312\python.exe" "%ProgramFiles%\Python312\python.exe" "%SystemDrive%\Python312\python.exe" "%LOCALAPPDATA%\Programs\Python\Python313\python.exe" "%ProgramFiles%\Python313\python.exe" "%SystemDrive%\Python313\python.exe") do call :choose "%%~P"
)
if not defined PYTHON_EXE (
  for /f "delims=" %%P in ('where python.exe 2^>nul') do call :choose "%%P"
)
if not defined PYTHON_EXE goto :missing_python

:create_venv
"%PYTHON_EXE%" -m venv .venv || goto :fail

:validate_venv
.venv\Scripts\python.exe -c "import sys; raise SystemExit(not (sys.version_info[:2] in ((3,12),(3,13)) and sys.prefix != sys.base_prefix))" || goto :invalid_venv
.venv\Scripts\python.exe -m pip install -r requirements.txt || goto :fail
.venv\Scripts\python.exe -m pip check || goto :fail
.venv\Scripts\python.exe -m ipykernel install --sys-prefix --name sub_study --display-name "sub_study (.venv)" || goto :fail
.venv\Scripts\python.exe scripts\check_environment.py || goto :fail
echo Setup complete. Select sub_study (.venv) or .venv in VS Code.
exit /b 0

:choose
if defined PYTHON_EXE exit /b 0
if not exist "%~1" exit /b 0
set "CANDIDATE=%~1"
rem Ignore Windows Store app execution aliases; never launch the Store.
if /i not "%CANDIDATE:\WindowsApps\=%"=="%CANDIDATE%" exit /b 0
"%CANDIDATE%" -c "import sys; raise SystemExit(sys.version_info[:2] not in ((3,12),(3,13)))" >nul 2>&1
if not errorlevel 1 set "PYTHON_EXE=%CANDIDATE%"
exit /b 0

:missing_python
echo No usable Python 3.12 or 3.13 found. No automatic install or PATH change performed.
echo Install Python 3.12 or 3.13, or pass its full executable path:
echo scripts\setup.bat "C:\path\to\python.exe"
exit /b 1

:invalid_venv
echo Existing .venv is incomplete or not Python 3.12/3.13. It has NOT been deleted.
echo Preserve or rename it manually before rebuilding. See docs/guides/setup.md.
exit /b 1

:fail
echo Setup failed. Review the error above and docs/guides/setup.md.
exit /b 1
