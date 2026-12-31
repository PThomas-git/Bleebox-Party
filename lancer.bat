@echo off
rem Lance Bleebox sous Windows, avec mise a jour depuis GitHub
cd /d "%~dp0"
if exist .git git pull --ff-only -q
start "" http://localhost:8000/ecran
python server.py %*
pause
