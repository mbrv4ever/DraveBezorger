@echo off
cd /d "%~dp0"
for %%V in (3.12 3.11 3.10) do (
  py -%%V -c "import pygame" >nul 2>&1 && ( py -%%V bezorger.py & exit /b )
)
echo pygame ontbreekt. Installeren met: py -3.10 -m pip install pygame
pause
