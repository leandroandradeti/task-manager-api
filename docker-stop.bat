@echo off
echo ========================================
echo   Task Manager API - Parando Docker
echo ========================================
echo.

echo Parando container...
docker stop task-api

echo Removendo container...
docker rm task-api

echo.
echo Container removido com sucesso!
echo.
pause
