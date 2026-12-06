@echo off
start "" /min pythonw "%~dp0gardien.py"
if errorlevel 1 start "" /min python "%~dp0gardien.py"
