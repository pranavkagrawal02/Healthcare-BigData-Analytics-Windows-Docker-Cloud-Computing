@echo off
setlocal
cd /d "%~dp0"
echo Creating HDFS folders...
docker compose exec namenode bash /project/scripts/initialize_hdfs.sh
if errorlevel 1 goto :error
echo Loading CSV/JSON data into HDFS...
docker compose exec namenode bash /project/scripts/load_hdfs.sh
if errorlevel 1 goto :error
echo.
echo HDFS loading complete.
echo Check the NameNode UI: http://localhost:9870
exit /b 0
:error
echo HDFS loading failed. Check "docker compose ps" and "docker compose logs namenode".
exit /b 1
