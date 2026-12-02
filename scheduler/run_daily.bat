@echo off
REM Windows Task Scheduler entry point. Set "Start in" to the project folder.
cd /d "%~dp0.."
if not exist logs mkdir logs
python automation\daily_runner.py >> logs\daily_runner.log 2>&1
