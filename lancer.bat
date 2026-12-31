@echo off
rem Lance Bleebox : double-clic, ou lancer.bat --port 8001 --ip 192.168.1.20
cd /d "%~dp0"
py -3 -c "" >nul 2>&1 && (py -3 lancer.py %* & pause & exit /b)
python -c "" >nul 2>&1 && (python lancer.py %* & pause & exit /b)
echo Il faut Python 3 : https://www.python.org/downloads/
pause
