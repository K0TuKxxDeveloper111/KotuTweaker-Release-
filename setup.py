# setup.py — Установщик KotiTweaker
# Запусти этот файл один раз, чтобы создать всю структуру проекта

import os

def create_file(filepath: str, content: str):
    """Создаёт файл с содержимым."""
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"  ✅ Создан: {filepath}")

def main():
    print("\n" + "=" * 60)
    print("  🚀 KotiTweaker — Установщик структуры проекта")
    print("=" * 60 + "\n")

    # Создаём структуру папок
    folders = [
        "scripts/system",
        "scripts/explorer",
        "scripts/performance",
        "scripts/privacy",
    ]

    for folder in folders:
        os.makedirs(folder, exist_ok=True)
        print(f"  📂 Папка: {folder}")

    print()

    # Создаём .bat-файлы
    print("  Создаём .bat-файлы...")

    create_file("scripts/system/disable_update.bat", """@echo off
title KotiTweaker - Отключение Windows Update
color 0A

echo ================================================
echo   KotiTweaker - Отключение Windows Update
echo ================================================
echo.

echo [1/3] Остановка службы Windows Update...
net stop wuauserv >nul 2>&1
net stop UsoSvc >nul 2>&1
echo       Готово!

echo [2/3] Отключение службы в реестре...
reg add "HKLM\\SYSTEM\\CurrentControlSet\\Services\\wuauserv" /v Start /t REG_DWORD /d 4 /f >nul
reg add "HKLM\\SYSTEM\\CurrentControlSet\\Services\\UsoSvc" /v Start /t REG_DWORD /d 4 /f >nul
echo       Готово!

echo [3/3] Блокировка серверов обновлений...
echo 127.0.0.1 windowsupdate.com >> %windir%\\system32\\drivers\\etc\\hosts
echo 127.0.0.1 update.microsoft.com >> %windir%\\system32\\drivers\\etc\\hosts
echo       Готово!

echo.
echo ✅ Windows Update успешно отключён!
echo.
pause
""")

    create_file("scripts/system/clear_cache.bat", """@echo off
title KotiTweaker - Очистка кэша Windows Update
color 0A

echo ================================================
echo   KotiTweaker - Очистка кэша обновлений
echo ================================================
echo.

echo Остановка службы...
net stop wuauserv >nul 2>&1
net stop bits >nul 2>&1

echo Удаление папки SoftwareDistribution...
if exist "%SystemRoot%\\SoftwareDistribution" (
    rd /s /q "%SystemRoot%\\SoftwareDistribution"
    echo Папка SoftwareDistribution удалена!
) else (
    echo Папка SoftwareDistribution не найдена.
)

echo Запуск службы...
net start wuauserv >nul 2>&1
net start bits >nul 2>&1

echo.
echo ✅ Кэш обновлений очищен!
echo.
pause
""")

    create_file("scripts/explorer/classic_context.bat", """@echo off
title KotiTweaker - Классическое контекстное меню
color 0A

echo ================================================
echo   KotiTweaker - Классическое контекстное меню
echo ================================================
echo.

echo Добавление ключа реестра...
reg add "HKCU\\Software\\Classes\\CLSID\\{86ca1aa0-34aa-4e8b-a509-50c905bae2a2}\\InprocServer32" /f /ve
echo.
echo Перезапуск проводника...
taskkill /f /im explorer.exe >nul 2>&1
start explorer.exe
echo.
echo ✅ Классическое контекстное меню активировано!
echo.
pause
""")

    create_file("scripts/performance/optimize_services.bat", """@echo off
title KotiTweaker - Оптимизация служб
color 0A

echo ================================================
echo   KotiTweaker - Оптимизация служб
echo ================================================
echo.

echo Отключение SysMain (Superfetch)...
sc stop SysMain >nul 2>&1
sc config SysMain start= disabled >nul 2>&1

echo Отключение Windows Search...
sc stop WSearch >nul 2>&1
sc config WSearch start= disabled >nul 2>&1

echo Отключение Connected User Experiences and Telemetry...
sc stop DiagTrack >nul 2>&1
sc config DiagTrack start= disabled >nul 2>&1

echo.
echo ✅ Службы оптимизированы!
echo.
pause
""")

    create_file("scripts/privacy/disable_telemetry.bat", """@echo off
title KotiTweaker - Отключение телеметрии
color 0A

echo ================================================
echo   KotiTweaker - Отключение телеметрии
echo ================================================
echo.

echo Отключение DiagTrack...
sc stop DiagTrack >nul 2>&1
sc config DiagTrack start= disabled >nul 2>&1

echo Настройка уровня телеметрии...
reg add "HKLM\\SOFTWARE\\Policies\\Microsoft\\Windows\\DataCollection" /v AllowTelemetry /t REG_DWORD /d 0 /f >nul

echo Блокировка серверов телеметрии...
echo 127.0.0.1 vortex.data.microsoft.com >> %windir%\\system32\\drivers\\etc\\hosts
echo 127.0.0.1 settings-win.data.microsoft.com >> %windir%\\system32\\drivers\\etc\\hosts
echo.
echo ✅ Телеметрия отключена!
echo.
pause
""")

    # Создаём пустой .gitkeep для пустых папок (опционально)
    print("\n" + "=" * 60)
    print("  ✅ Готово! Структура проекта создана.")
    print()
    print("  Теперь создай 3 Python-файла:")
    print("    📄 kotitweaker.py    — главное меню")
    print("    📄 config.py         — конфигурация твиков")
    print("    📄 tweaker_core.py   — ядро программы")
    print()
    print("  Затем запусти:")
    print("    python kotitweaker.py")
    print("=" * 60 + "\n")

if __name__ == "__main__":
    main()