# tweaker_core.py — Ядро для работы с твиками

import subprocess
import os
import sys
import ctypes


class TweakerCore:
    """Ядро KotiTweaker — отвечает за запуск твиков и проверку окружения."""

    def __init__(self):
        if getattr(sys, "frozen", False):
            # Запущен как .exe (PyInstaller)
            self.base_dir = os.path.dirname(os.path.abspath(sys.executable))
        else:
            # Запущен как .py
            self.base_dir = os.path.dirname(os.path.abspath(__file__))

    def is_admin(self) -> bool:
        try:
            return ctypes.windll.shell32.IsUserAnAdmin()
        except Exception:
            return False

    def run_as_admin(self):
        if not self.is_admin():
            print("\n⚠️  Требуется перезапуск с правами администратора...")
            ctypes.windll.shell32.ShellExecuteW(
                None, "runas", sys.executable, " ".join(sys.argv), None, 1
            )
            sys.exit(0)

    def run_bat_script(self, script_path: str, requires_admin: bool = False) -> bool:
        full_path = os.path.join(self.base_dir, script_path)

        if not os.path.isfile(full_path):
            print(f"\n❌ Ошибка: Файл не найден — {full_path}")
            print(f"   Создайте этот .bat-файл, чтобы твик работал.")
            return False

        if requires_admin and not self.is_admin():
            print("\n⚠️  Этот твик требует прав администратора.")
            print("   Запустите KotiTweaker от имени администратора.")
            choice = input("   Перезапустить с правами администратора? (y/n): ").strip().lower()
            if choice in ("y", "yes", "д", "да"):
                self.run_as_admin()
            return False

        try:
            print(f"\n▶ Запуск: {os.path.basename(full_path)}")
            print("─" * 60)

            result = subprocess.run(
                ["cmd", "/c", full_path],
                cwd=self.base_dir,
                capture_output=False,
            )

            print("─" * 60)

            if result.returncode == 0:
                print(f"✅ Твик выполнен успешно!")
                return True
            else:
                print(f"⚠️  Твик завершён с кодом: {result.returncode}")
                return False

        except Exception as e:
            print(f"\n❌ Ошибка при запуске: {e}")
            return False

    def check_environment(self):
        print(f"  Права администратора: {'✅ Да' if self.is_admin() else '❌ Нет'}")
        print(f"  Рабочая папка: {self.base_dir}")