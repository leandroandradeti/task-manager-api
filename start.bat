@echo off
echo ========================================
echo   Task Manager API - Iniciando Servidor
echo ========================================
echo.

REM Ativar ambiente virtual
echo [1/3] Ativando ambiente virtual...
call venv\Scripts\activate.bat

REM Instalar/Atualizar dependencias
echo.
echo [2/3] Instalando dependencias...
pip install -r requirements.txt --quiet

REM Iniciar servidor
echo.
echo [3/3] Iniciando servidor...
echo.
echo ========================================
echo   Servidor rodando em:
echo   http://localhost:8000
echo   
echo   Documentacao Swagger:
echo   http://localhost:8000/
echo.
echo   Pressione Ctrl+C para parar
echo ========================================
echo.

uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
