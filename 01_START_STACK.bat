@echo off
setlocal
cd /d "%~dp0"
echo Starting Healthcare Big Data stack...
docker compose up -d namenode datanode resourcemanager nodemanager spark-master spark-worker mongodb hive dashboard
if errorlevel 1 goto :error
echo.
echo Stack started. Wait about 30-60 seconds, then open:
echo HDFS NameNode UI:        http://localhost:9870
echo YARN ResourceManager:    http://localhost:8088
echo Spark Master UI:         http://localhost:8080
echo Spark Worker UI:         http://localhost:8081
echo HiveServer2 Web UI:      http://localhost:10002
echo Dashboard:               http://localhost:8501
exit /b 0
:error
echo Failed to start Docker stack. Check that Docker Desktop is running.
exit /b 1
