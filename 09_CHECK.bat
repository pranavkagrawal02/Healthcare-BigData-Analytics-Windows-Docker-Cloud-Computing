@echo off
cd /d "%~dp0"
docker compose ps
echo.
echo HDFS report:
docker compose exec namenode hdfs dfsadmin -report
echo.
echo YARN nodes:
docker compose exec resourcemanager yarn node -list
pause
