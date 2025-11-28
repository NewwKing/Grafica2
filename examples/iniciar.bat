@echo off
title 🤖 ROBOT-LLA — Franz Villca Aro (Llallagua)
color 0a

echo.
echo 🌟 Paso 1: Asegurando Ollama...
powershell -Command "if (-not (Get-Process ollama -ErrorAction SilentlyContinue)) { Start-Process ollama; timeout /t 5 }"
echo ✅ Ollama verificado.

echo.
echo 🌟 Paso 2: Iniciando IA (Flask en puerto 5000)...
start "🤖 ROBOT-LLA (IA)" powershell -Command "cd '%~dp0'; python server.py"

timeout /t 5 >nul

echo.
echo 🌟 Paso 3: Iniciando Portal 3D (puerto 8000)...
start "🌐 Portal 3D" powershell -Command "cd '%~dp0/examples'; python -m http.server 8000"

timeout /t 2 >nul

echo.
echo 🌐 Abriendo carga1.html...
start http://localhost:8000/carga1.html

echo.
echo ✅ Listo, bro.
echo    - 🤖 IA: puerto 5000
echo    - 🌐 Portal: puerto 8000
echo    - 💬 Presiona 'R' o escribe para hablar con ROBOT-LLA.
echo.
echo 🇧🇴 ¡Orgullo verde y blanco, mijo! jsjsj
pause