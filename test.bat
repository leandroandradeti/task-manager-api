@echo off
echo ========================================
echo   Task Manager API - Executando Testes
echo ========================================
echo.

REM Ativar ambiente virtual
call venv\Scripts\activate.bat

REM Executar testes
echo Rodando testes...
echo.
pytest tests/ -v --cov=app --cov-report=term-missing

echo.
echo ========================================
echo   Testes concluidos!
echo ========================================
echo.
pause
