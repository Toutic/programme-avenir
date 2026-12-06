@echo off
if exist "%~dp0gardien.exe" goto exe
start "" /min pythonw "%~dp0gardien.py"
if errorlevel 1 start "" /min python "%~dp0gardien.py"
goto fin
:exe
start "" /min "%~dp0gardien.exe"
:fin
