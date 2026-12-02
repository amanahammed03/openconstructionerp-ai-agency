@echo off
REM Windows Task Scheduler entry point. Set "Start in" to the project folder.
cd /d "%~dp0.."
if not exist logs mkdir logs
REM Task Scheduler may not see your PATH, so prefer the full interpreter path.
set "PY=C:\Python315\python.exe"
if not exist "%PY%" set "PY=python"
echo ==== %DATE% %TIME% ==== >> logs\daily_runner.log
"%PY%" automation\daily_runner.py >> logs\daily_runner.log 2>&1

REM Publish: push the refreshed dashboard, ledger and reports so GitHub Pages updates.
git remote get-url origin >nul 2>&1 || goto :eof
git add dashboard/index.html ledger reports outputs >> logs\daily_runner.log 2>&1
git diff --cached --quiet && goto :eof
git commit -m "Daily run %DATE%" >> logs\daily_runner.log 2>&1
git push origin main >> logs\daily_runner.log 2>&1
