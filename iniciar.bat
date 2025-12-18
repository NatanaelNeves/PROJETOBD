@echo off
echo ==========================================
echo   Sistema de Gestao de Estoque
echo ==========================================
echo.

cd /d "%~dp0\app"

echo Verificando Python...
python --version
if errorlevel 1 (
    echo ERRO: Python nao encontrado!
    echo Instale Python de: https://www.python.org/downloads/
    pause
    exit
)

echo.
echo Iniciando aplicacao...
echo.
python main.py

pause