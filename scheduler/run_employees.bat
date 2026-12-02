@echo off
REM Task Scheduler entry point for the AI employees (runs before the Chief at 10:30).
cd /d "%~dp0.."
if not exist logs mkdir logs
set "PY=C:\Python315\python.exe"
if not exist "%PY%" set "PY=python"
echo ==== %DATE% %TIME% ==== >> logs\employee_runner.log
"%PY%" automation\employee_runner.py >> logs\employee_runner.log 2>&1
