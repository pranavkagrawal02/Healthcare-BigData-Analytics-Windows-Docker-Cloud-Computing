@echo off
setlocal
cd /d "%~dp0"
echo Generating synthetic healthcare data.
echo This creates 100,000 patients, 300,000 visits, 1,000,000 lab results and 50,000 clinical notes.
echo.
docker compose --profile tools run --rm generator python /project/spark/data_generator.py --patients 100000 --visits 300000 --labs 1000000 --notes 50000
if errorlevel 1 goto :error
echo.
echo Data generation complete. Files are in the data folder.
exit /b 0
:error
echo Data generation failed. Make sure Docker Desktop is running and you have enough disk space.
exit /b 1
