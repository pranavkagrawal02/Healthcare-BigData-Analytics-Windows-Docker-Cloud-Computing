@echo off
cd /d "%~dp0"
docker compose down
echo Stack stopped. Data volumes were kept.
