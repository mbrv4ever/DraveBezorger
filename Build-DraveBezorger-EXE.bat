@echo off
title DraveBezorger - EXE bouwen
rem Copyright (C) 2026 Dravenlock (Roger ^& Claudio). GNU GPL v3.0.
cd /d "%~dp0"
set "APPN=DraveBezorger"
py -3.10 make_icon.py || goto mislukt
py -3.10 -m PyInstaller --noconfirm --clean --windowed --onedir --name %APPN% --icon "%~dp0assets\icon.ico" --exclude-module tkinter bezorger.py
if errorlevel 1 goto mislukt
if not exist "dist\%APPN%\%APPN%.exe" ( echo GEEN EXE GEVONDEN ^& goto mislukt )
xcopy /e /i /y assets "dist\%APPN%\assets" >nul
if exist DraveBezorger_snelgids.pdf copy /y DraveBezorger_snelgids.pdf "dist\%APPN%\" >nul
rmdir /s /q build 2>nul
del /q %APPN%.spec 2>nul
echo KLAAR: dist\%APPN%\%APPN%.exe
exit /b 0
:mislukt
echo BOUWEN MISLUKT
exit /b 1
