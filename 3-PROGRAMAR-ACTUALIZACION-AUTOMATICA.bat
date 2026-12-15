@echo off
title GRUPO ELYON - Programar actualizacion (lun-vie 10 a 18, sab-dom 11)
cd /d "%~dp0"
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0_programar_tarea.ps1"
