@echo off
setlocal
cd /d "%~dp0"
echo Loading patient master data and Spark alert results into MongoDB...
docker compose --profile tools run --rm mongo-loader
if errorlevel 1 goto :error
echo.
echo MongoDB load complete.
echo MongoDB port: 27017
exit /b 0
:error
echo MongoDB load failed. Check: docker compose logs mongodb
exit /b 1
