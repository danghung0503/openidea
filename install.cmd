@echo off
rem Run install.ps1 even when the execution policy blocks scripts (this run only).
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0install.ps1" %*
pause
