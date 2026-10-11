@echo off
setlocal
cd /d "%~dp0"
echo Running PySpark distributed analytics...
docker compose exec spark-master bash /project/scripts/run_spark.sh
if errorlevel 1 goto :error
echo.
echo Spark analytics complete. Results are in the results folder.
echo Spark UI: http://localhost:8080
exit /b 0
:error
echo Spark failed. Check: docker compose logs spark-master and docker compose logs spark-worker
exit /b 1
