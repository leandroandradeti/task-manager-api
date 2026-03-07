@echo off
echo ========================================
echo   Task Manager API - Setup Inicial
echo ========================================
echo.

REM Verificar se Python esta instalado
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERRO] Python nao encontrado!
    echo Por favor, instale Python 3.11 ou superior.
    pause
    exit /b 1
)

echo [1/3] Python encontrado:
python --version
echo.

REM Criar ambiente virtual
echo [2/3] Criando ambiente virtual...
if exist venv (
    echo Ambiente virtual ja existe. Pulando...
) else (
    python -m venv venv
    echo Ambiente virtual criado com sucesso!
)
echo.

REM Ativar e instalar dependencias
echo [3/3] Instalando dependencias...
call venv\Scripts\activate.bat
pip install --upgrade pip
pip install -r requirements.txt

echo.
echo ========================================
echo   Setup concluido com sucesso!
echo ========================================
echo.
echo Proximos passos:
echo   1. Execute: start.bat
echo   2. Acesse: http://localhost:8000
echo.
pause
