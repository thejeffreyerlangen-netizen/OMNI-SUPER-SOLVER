@echo off
title Omni Verification Panel
cd /d "%~dp0"
echo.
echo  Omni Verification Panel
echo  =======================
echo.
where python >nul 2>&1
if %ERRORLEVEL%==0 (
  python start_omni.py
  goto :eof
)
where py >nul 2>&1
if %ERRORLEVEL%==0 (
  py -3 start_omni.py
  goto :eof
)
echo Python nicht gefunden. Oeffne Panel direkt im Browser...
start "" "%~dp0webpanel\index.html"
echo.
echo Tipp: Python von python.org installieren fuer lokalen Server (empfohlen).
pause
