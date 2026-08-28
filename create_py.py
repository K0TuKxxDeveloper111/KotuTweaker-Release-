# create_py.py — автоматически создаёт kotitweaker.py и tweaker_core.py
# Запуск: python create_py.py

CORE = r'''# tweaker_core.py — Ядро для работы с твиками

import subprocess
import os
import sys
import ctypes


class TweakerCore:
    """Ядро KotiTweaker — отвечает за запуск твиков и проверку окружения."""

    def __init__(self):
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
'''

MAIN = r'''# kotitweaker.py — Главное CLI-меню KotiTweaker

import os
import sys
from config import TWEAKS_CONFIG, APP_INFO
from tweaker_core import TweakerCore


class UI:
    WIDTH = 62
    V = "║"
    VL = "╠"
    BL = "╚"

    @staticmethod
    def banner():
        print()
        print(f"╔{'═' * UI.WIDTH}╗")
        print(f"║{'':^{UI.WIDTH}}║")
        print(f"║{'K o t i T w e a k e r':^{UI.WIDTH}}║")
        print(f"║{'':^{UI.WIDTH}}║")
        print(f"║{'Версия: ' + APP_INFO['version']:^{UI.WIDTH}}║")
        print(f"║{'Настраиваем Windows под тебя!':^{UI.WIDTH}}║")
        print(f"║{'':^{UI.WIDTH}}║")
        print(f"╚{'═' * UI.WIDTH}╝")

    @staticmethod
    def line(text: str, indent: int = 2):
        inner = UI.WIDTH - 2
        space = inner - indent - len(text)
        if space < 0:
            space = 0
        print(f"{UI.V}{' ' * indent}{text}{' ' * space}{UI.V}")

    @staticmethod
    def footer():
        print(f"{UI.BL}{'═' * UI.WIDTH}╝")

    @staticmethod
    def clear_screen():
        os.system("cls" if os.name == "nt" else "clear")

    @staticmethod
    def pause():
        input("\n  Нажмите Enter, чтобы вернуться...")


class KotiTweakerApp:

    def __init__(self):
        self.core = TweakerCore()
        self.ui = UI()

    def print_main_menu(self):
        self.ui.clear_screen()
        self.ui.banner()
        print()
        self.core.check_environment()
        print()

        categories = list(TWEAKS_CONFIG.keys())
        for i, cat_key in enumerate(categories, 1):
            cat = TWEAKS_CONFIG[cat_key]
            count = len(cat["tweaks"])
            self.ui.line(f"[{i}] 📂 {cat['name']} ({count} твиков)")
            self.ui.line(f"    └─ {cat['description']}", indent=0)

        self.ui.line("")
        self.ui.line("[0] 🚪 Выход")
        self.ui.line("[I] ℹ️  Информация о программе")
        self.ui.footer()

    def print_category_menu(self, cat_key: str):
        cat = TWEAKS_CONFIG[cat_key]
        self.ui.clear_screen()
        print(f"\n╔{'═' * UI.WIDTH}╗")
        print(f"║{'':^{UI.WIDTH}}║")
        print(f"║{'📂 ' + cat['name']:^{UI.WIDTH}}║")
        print(f"║{'':^{UI.WIDTH}}║")
        print(f"╚{'═' * UI.WIDTH}╝")

        tweaks = cat["tweaks"]
        if not tweaks:
            self.ui.line("")
            self.ui.line("🔒 В этой категории пока нет твиков.")
            self.ui.line("Добавьте их в config.py!")
        else:
            for i, tweak in enumerate(tweaks, 1):
                self.ui.line("")
                self.ui.line(f"[{i}] ⚙️  {tweak['name']}")
                self.ui.line(f"    └─ {tweak['description']}", indent=0)
                if tweak.get("requires_admin"):
                    self.ui.line("    └─ 🔐 Требует прав администратора", indent=0)

        self.ui.line("")
        self.ui.line("[0] ⬅️  Назад в главное меню")
        self.ui.footer()

    def run_tweak(self, cat_key: str, tweak_index: int):
        tweaks = TWEAKS_CONFIG[cat_key]["tweaks"]
        if tweak_index < 0 or tweak_index >= len(tweaks):
            return
        tweak = tweaks[tweak_index]

        self.ui.clear_screen()
        print(f"\n╔{'═' * UI.WIDTH}╗")
        print(f"║{'':^{UI.WIDTH}}║")
        print(f"║{'⚙️  Подтверждение запуска':^{UI.WIDTH}}║")
        print(f"║{'':^{UI.WIDTH}}║")
        print(f"╚{'═' * UI.WIDTH}╝")

        self.ui.line("")
        self.ui.line(f"Твик: {tweak['name']}")
        self.ui.line(f"Описание: {tweak['description']}")
        self.ui.line(f"Скрипт: {tweak['script']}")
        self.ui.line(f"Требует админа: {'Да' if tweak.get('requires_admin') else 'Нет'}")

        if tweak.get("warning"):
            self.ui.line("")
            self.ui.line(f"⚠️  {tweak['warning']}")

        self.ui.line("")
        self.ui.line("[1] ✅ Запустить твик")
        self.ui.line("[0] ⬅️  Отмена")
        self.ui.footer()

        choice = input("\n  Ваш выбор: ").strip()

        if choice == "1":
            self.ui.clear_screen()
            print(f"\n{'═' * 62}")
            print(f"  ▶ Выполняется: {tweak['name']}")
            print(f"{'═' * 62}\n")

            success = self.core.run_bat_script(
                tweak["script"],
                tweak.get("requires_admin", False)
            )

            if success:
                self.ui.line("")
                self.ui.line("🎉 Готово! Твик успешно применён.")
                self.ui.line("💡 Совет: Перезагрузите компьютер,")
                self.ui.line("   чтобы все изменения вступили в силу.")
            else:
                self.ui.line("")
                self.ui.line("❌ Твик не был выполнен.")

            self.ui.pause()

    def show_info(self):
        self.ui.clear_screen()
        print(f"\n╔{'═' * UI.WIDTH}╗")
        print(f"║{'':^{UI.WIDTH}}║")
        print(f"║{'ℹ️  О программе':^{UI.WIDTH}}║")
        print(f"║{'':^{UI.WIDTH}}║")
        print(f"╚{'═' * UI.WIDTH}╝")
        self.ui.line("")
        self.ui.line(f"📦 {APP_INFO['name']} v{APP_INFO['version']}")
        self.ui.line(f"👤 Автор: {APP_INFO['author']}")
        self.ui.line(f"📝 {APP_INFO['description']}")
        self.ui.line("")
        self.ui.line("📁 Как добавить новые твики:")
        self.ui.line("   1. Создайте .bat-файл в папке scripts/")
        self.ui.line("   2. Откройте config.py")
        self.ui.line("   3. Добавьте твик в нужную категорию")
        self.ui.line("   4. Запустите KotiTweaker — твик в меню!")
        self.ui.line("")
        self.ui.line("🔗 Вдохновлено: MakuTweaker")
        self.ui.line("💻 Написано на: Python 3")
        self.ui.line("")
        self.ui.footer()
        self.ui.pause()

    def _run_category(self, cat_key: str):
        while True:
            self.print_category_menu(cat_key)
            choice = input("\n  Выберите твик: ").strip()
            tweaks = TWEAKS_CONFIG[cat_key]["tweaks"]

            if choice == "0":
                break
            elif choice.isdigit() and 1 <= int(choice) <= len(tweaks):
                self.run_tweak(cat_key, int(choice) - 1)
            else:
                print("\n  ❌ Неверный выбор. Попробуйте снова.")
                input("  Нажмите Enter...")

    def run(self):
        while True:
            self.print_main_menu()
            choice = input("\n  Выберите категорию: ").strip().lower()
            categories = list(TWEAKS_CONFIG.keys())

            if choice == "0":
                print("\n  👋 До встречи! Спасибо за использование KotiTweaker.\n")
                break
            elif choice == "i":
                self.show_info()
            elif choice.isdigit() and 1 <= int(choice) <= len(categories):
                self._run_category(categories[int(choice) - 1])
            else:
                print("\n  ❌ Неверный выбор. Попробуйте снова.")
                input("  Нажмите Enter...")


if __name__ == "__main__":
    try:
        app = KotiTweakerApp()
        app.run()
    except KeyboardInterrupt:
        print("\n\n  👋 Прервано пользователем. До встречи!\n")
        sys.exit(0)
'''

with open("tweaker_core.py", "w", encoding="utf-8") as f:
    f.write(CORE)
print("✅ Создан tweaker_core.py")

with open("kotitweaker.py", "w", encoding="utf-8") as f:
    f.write(MAIN)
print("✅ Создан kotitweaker.py")

print("\n🚀 Теперь запусти: python kotitweaker.py")