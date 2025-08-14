@echo off
REM Скрипт для установки зависимостей проекта

echo Установка Python-зависимостей...
echo.

REM Проверка, что Python установлен
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Ошибка: Python не найден. Установите Python и добавьте его в PATH.
    pause
    exit /b 1
)

REM Создание виртуального окружения
echo Создание виртуального окружения...
python -m venv venv
if %errorlevel% neq 0 (
    echo Ошибка при создании venv. Проверьте доступность python -m venv.
    pause
    exit /b 1
)

REM Активация venv и установка зависимостей
echo Активация venv и установка requirements.txt...
call venv\Scripts\activate
pip install --upgrade pip
pip install -r requirements.txt

if %errorlevel% neq 0 (
    echo Ошибка при установке зависимостей.
    pause
    exit /b 1
)

echo.
echo Успешно! Виртуальное окружение создано в папке venv.
echo Для активации вручную выполните: venv\Scripts\activate
pause