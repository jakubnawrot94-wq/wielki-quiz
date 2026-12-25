@echo off
chcp 65001 >nul
echo Sprawdzam gre, to potrwa okolo minuty...
del "%~dp0sprawdzenie\wynik.txt" 2>nul
start "" /wait "%~dp0program\Wyprawa.exe" --sprawdz
set KOD=%errorlevel%
type "%~dp0sprawdzenie\wynik.txt"
exit /b %KOD%
