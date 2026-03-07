@echo off
echo ========================================
echo   Task Manager API - Docker Build
echo ========================================
echo.

REM Build da imagem Docker
echo [1/2] Construindo imagem Docker...
docker build -t task-manager-api:latest .

if errorlevel 1 (
    echo.
    echo [ERRO] Falha ao construir imagem Docker!
    pause
    exit /b 1
)

echo.
echo [2/2] Iniciando container...
docker run -d -p 8000:8000 --name task-api task-manager-api:latest

if errorlevel 1 (
    echo.
    echo [AVISO] Container pode ja estar rodando.
    echo Para parar: docker stop task-api
    echo Para remover: docker rm task-api
    pause
    exit /b 1
)

echo.
echo ========================================
echo   Container iniciado com sucesso!
echo ========================================
echo.
echo Servidor rodando em: http://localhost:8000
echo.
echo Comandos uteis:
echo   Ver logs:      docker logs -f task-api
echo   Parar:         docker stop task-api
echo   Remover:       docker rm task-api
echo.
pause
