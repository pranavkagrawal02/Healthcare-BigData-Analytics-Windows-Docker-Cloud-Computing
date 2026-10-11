@echo off
setlocal
cd /d "%~dp0"
echo Running Hadoop MapReduce Streaming job...
docker compose exec namenode bash /project/scripts/run_mapreduce.sh
if errorlevel 1 goto :error
echo.
echo MapReduce job complete. Check YARN UI: http://localhost:8088
exit /b 0
:error
echo MapReduce failed. Check ResourceManager and NodeManager logs.
exit /b 1
