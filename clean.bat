@echo off
echo ========================================
echo   Task Manager API - Limpeza
echo ========================================
echo.

echo Limpando cache Python...

REM Remover __pycache__
for /d /r . %%d in (__pycache__) do @if exist "%%d" rd /s /q "%%d"

REM Remover .pyc
del /s /q *.pyc 2>nul

REM Remover arquivos de teste
if exist .pytest_cache rd /s /q .pytest_cache
if exist .coverage del /q .coverage
if exist htmlcov rd /s /q htmlcov

REM Remover banco de dados
if exist tasks.db del /q tasks.db
if exist test_tasks.db del /q test_tasks.db

echo.
echo Limpeza concluida!
echo.
pause
