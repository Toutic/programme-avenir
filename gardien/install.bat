@echo off
set DEST=%APPDATA%\Microsoft\Windows\Start Menu\Programs\Startup\gardien.bat
if exist "%~dp0gardien.exe" goto exe
> "%DEST%" echo @echo off
>> "%DEST%" echo start "" /min pythonw "%~dp0gardien.py"
>> "%DEST%" echo if errorlevel 1 start "" /min python "%~dp0gardien.py"
goto fin
:exe
> "%DEST%" echo @echo off
>> "%DEST%" echo start "" /min "%~dp0gardien.exe"
:fin
echo Installe ! Le gardien demarrera a chaque ouverture de session.
pause
