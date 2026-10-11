@echo off
setlocal
cd /d "%~dp0"
echo Waiting briefly for HiveServer2...
timeout /t 10 /nobreak >nul
echo Running Hive table creation and analytics...
docker compose exec hive bash /project/scripts/run_hive.sh
if errorlevel 1 goto :error
echo.
echo Hive demonstration complete.
echo HiveServer2 Web UI: http://localhost:10002
exit /b 0
:error
echo Hive failed. Run: docker compose logs hive
exit /b 1
