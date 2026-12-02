#!/usr/bin/env bash
# cron / launchd entry point. Example crontab line (10:30 every weekday):
#   30 10 * * 1-5 /path/to/agency-project/scheduler/run_daily.sh
cd "$(dirname "$0")/.." || exit 1
mkdir -p logs
python3 automation/daily_runner.py >> logs/daily_runner.log 2>&1
