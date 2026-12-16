@echo off
setlocal
cd /d "%~dp0"
where py >nul 2>nul || (echo Install Python 3.12 with the Windows launcher first. & goto fail)
where codex >nul 2>nul || (echo Install Codex CLI and reopen this installer. & goto fail)
py -3.12 install_plugin.py
if errorlevel 1 goto fail
echo Installation complete. Open a new Codex chat.
pause
exit /b 0
:fail
echo Setup stopped. See the user manual for troubleshooting.
pause
exit /b 1
