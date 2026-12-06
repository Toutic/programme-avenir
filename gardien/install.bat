@echo off
set DEST=%APPDATA%\Microsoft\Windows\Start Menu\Programs\Startup\gardien.bat
> "%DEST%" echo @echo off
>> "%DEST%" echo start "" /min pythonw "%~dp0gardien.py"
>> "%DEST%" echo if errorlevel 1 start "" /min python "%~dp0gardien.py"
echo Installe ! Le gardien demarrera a chaque ouverture de session.
echo Pour l'essayer tout de suite : double-clique sur gardien.py (ou lance start-gardien.bat)
pause
