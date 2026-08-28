# kotitweaker_gui.py — GUI-версия KotiTweaker

import os
import subprocess
import threading
import tkinter as tk
from tkinter import messagebox

import customtkinter as ctk

from config import TWEAKS_CONFIG, APP_INFO
from tweaker_core import TweakerCore


class KotiTweakerGUI:

    def __init__(self):
        self.core = TweakerCore()
        self.theme = "dark"

        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        self.root = ctk.CTk()
        self.root.title(f"{APP_INFO['name']} v{APP_INFO['version']}")
        self.root.geometry("960x640")
        self.root.minsize(820, 560)

        # Иконка окна (если положишь icon.ico в корень)
        icon_path = os.path.join(self.core.base_dir, "icon.ico")
        if os.path.isfile(icon_path):
            try:
                self.root.iconbitmap(icon_path)
            except Exception:
                pass

        # ═══ Шапка ═══
        header = ctk.CTkFrame(self.root, height=60)
        header.pack(fill="x", padx=10, pady=(10, 5))
        header.pack_propagate(False)

        ctk.CTkLabel(header, text=f"🏠 {APP_INFO['name']}",
                     font=ctk.CTkFont(size=22, weight="bold")).pack(side="left", padx=15)
        ctk.CTkLabel(header, text=f"v{APP_INFO['version']}",
                     text_color="gray").pack(side="left")

        ctk.CTkLabel(header,
                     text="✅ Админ" if self.core.is_admin() else "⚠️ Нет прав админа"
                     ).pack(side="right", padx=10)

        self.theme_btn = ctk.CTkButton(header, text="☀️", width=40,
                                       fg_color="transparent",
                                       command=self.toggle_theme)
        self.theme_btn.pack(side="right", padx=5)

        ctk.CTkButton(header, text="🔄 Перезагрузка", width=120,
                      fg_color="transparent", border_width=1,
                      command=self.reboot_pc).pack(side="right", padx=5)

        # ═══ Тело ═══
        body = ctk.CTkFrame(self.root, fg_color="transparent")
        body.pack(fill="both", expand=True, padx=10, pady=5)

        self.sidebar = ctk.CTkFrame(body, width=230)
        self.sidebar.pack(side="left", fill="y", padx=(0, 5))
        self.sidebar.pack_propagate(False)

        self.content = ctk.CTkFrame(body)
        self.content.pack(side="left", fill="both", expand=True)

        self.status = ctk.CTkLabel(self.root, text="Готов к работе", anchor="w")
        self.status.pack(fill="x", padx=15, pady=(0, 10))

        # ═══ Категории ═══
        self.cat_buttons = {}
        for key, cat in TWEAKS_CONFIG.items():
            btn = ctk.CTkButton(self.sidebar, text=cat["name"],
                                fg_color="transparent",
                                hover_color=("gray75", "gray30"), anchor="w",
                                command=lambda k=key: self.show_category(k))
            btn.pack(fill="x", padx=5, pady=2)
            self.cat_buttons[key] = btn

        # ═══ Информация о ПК ═══
        ctk.CTkButton(self.sidebar, text="📊 Информация о ПК",
                      fg_color="transparent",
                      hover_color=("gray75", "gray30"), anchor="w",
                      command=self.show_sysinfo).pack(fill="x", padx=5, pady=2)

        self.scroll = ctk.CTkScrollableFrame(self.content)
        self.scroll.pack(fill="both", expand=True, padx=5, pady=5)

        self.show_category(list(TWEAKS_CONFIG.keys())[0])

    # ─── Тема ───
    def toggle_theme(self):
        self.theme = "light" if self.theme == "dark" else "dark"
        ctk.set_appearance_mode(self.theme)
        self.theme_btn.configure(text="🌙" if self.theme == "light" else "☀️")

    # ─── Перезагрузка ───
    def reboot_pc(self):
        if messagebox.askyesno("Перезагрузка", "Перезагрузить компьютер сейчас?"):
            subprocess.run(["shutdown", "/r", "/t", "0"])

    # ─── Категории ───
    def show_category(self, key):
        for k, btn in self.cat_buttons.items():
            btn.configure(fg_color=("gray80", "gray25") if k == key else "transparent")

        for w in self.scroll.winfo_children():
            w.destroy()

        cat = TWEAKS_CONFIG[key]
        ctk.CTkLabel(self.scroll, text=f"📂 {cat['name']}",
                     font=ctk.CTkFont(size=20, weight="bold")).pack(anchor="w", padx=10, pady=(10, 0))
        ctk.CTkLabel(self.scroll, text=cat["description"],
                     text_color="gray").pack(anchor="w", padx=10, pady=(0, 10))

        if not cat["tweaks"]:
            ctk.CTkLabel(self.scroll,
                         text="🔒 В этой категории пока нет твиков.\nДобавь их в config.py!",
                         text_color="gray").pack(padx=10, pady=20)

        for tweak in cat["tweaks"]:
            self._tweak_card(tweak)

    def _tweak_card(self, tweak):
        card = ctk.CTkFrame(self.scroll)
        card.pack(fill="x", padx=10, pady=5)

        left = ctk.CTkFrame(card, fg_color="transparent")
        left.pack(side="left", fill="x", expand=True, padx=10, pady=10)

        title = tweak["name"] + ("  🔐" if tweak.get("requires_admin") else "")
        ctk.CTkLabel(left, text=title, font=ctk.CTkFont(size=14, weight="bold"),
                     anchor="w").pack(anchor="w")
        ctk.CTkLabel(left, text=tweak["description"], text_color="gray",
                     anchor="w", wraplength=520, justify="left").pack(anchor="w")

        ctk.CTkButton(card, text="Применить", width=110,
                      command=lambda t=tweak: self.apply_tweak(t)
                      ).pack(side="right", padx=10, pady=10)

    # ─── Информация о ПК ───
    def show_sysinfo(self):
        for btn in self.cat_buttons.values():
            btn.configure(fg_color="transparent")
        for w in self.scroll.winfo_children():
            w.destroy()

        ctk.CTkLabel(self.scroll, text="📊 Информация о ПК",
                     font=ctk.CTkFont(size=20, weight="bold")).pack(anchor="w", padx=10, pady=10)
        self.sysinfo_label = ctk.CTkLabel(self.scroll, text="⏳ Собираю данные...",
                                          text_color="gray")
        self.sysinfo_label.pack(anchor="w", padx=10, pady=10)

        def worker():
            def ps(cmd):
                try:
                    return subprocess.run(["powershell", "-NoProfile", "-Command", cmd],
                                          capture_output=True, text=True
                                          ).stdout.strip() or "—"
                except Exception:
                    return "—"

            info = {
                "cpu": ps("(Get-CimInstance Win32_Processor).Name"),
                "ram": ps("[math]::Round((Get-CimInstance Win32_PhysicalMemory | Measure-Object Capacity -Sum).Sum / 1GB, 1)"),
                "gpu": ps("(Get-CimInstance Win32_VideoController | Select-Object -First 1).Name"),
                "os": ps("(Get-CimInstance Win32_OperatingSystem).Caption"),
                "disk": ps("[math]::Round((Get-CimInstance Win32_LogicalDisk -Filter \"DeviceID='C:'\").Size / 1GB, 1)"),
                "free": ps("[math]::Round((Get-CimInstance Win32_LogicalDisk -Filter \"DeviceID='C:'\").FreeSpace / 1GB, 1)"),
            }
            self.root.after(0, lambda: self._render_sysinfo(info))

        threading.Thread(target=worker, daemon=True).start()

    def _render_sysinfo(self, info):
        self.sysinfo_label.destroy()
        rows = [
            ("🖥️ Процессор", info["cpu"]),
            ("🧠 Оперативная память", f"{info['ram']} ГБ"),
            ("🎮 Видеокарта", info["gpu"]),
            ("🪟 Система", info["os"]),
            ("💾 Диск C:", f"{info['disk']} ГБ (свободно {info['free']} ГБ)"),
        ]
        for name, val in rows:
            card = ctk.CTkFrame(self.scroll)
            card.pack(fill="x", padx=10, pady=4)
            ctk.CTkLabel(card, text=name, width=170, anchor="w",
                         font=ctk.CTkFont(weight="bold")).pack(side="left", padx=10, pady=8)
            ctk.CTkLabel(card, text=val, anchor="w", wraplength=560,
                         justify="left").pack(side="left", padx=5, pady=8)

    # ─── Запуск твика ───
    def apply_tweak(self, tweak):
        path = os.path.join(self.core.base_dir, tweak["script"])

        if not os.path.isfile(path):
            messagebox.showerror("Ошибка",
                                 f"Файл не найден:\n{tweak['script']}\n\nСоздай этот .bat, чтобы твик работал.")
            return

        if tweak.get("requires_admin") and not self.core.is_admin():
            if messagebox.askyesno("Нужны права администратора",
                                   "Этот твик требует прав администратора.\n\nПерезапустить KotiTweaker от имени админа?"):
                self.core.run_as_admin()
            return

        if tweak.get("warning"):
            if not messagebox.askyesno("⚠️ Внимание", f"{tweak['warning']}\n\nПродолжить?"):
                return

        if not messagebox.askyesno("Подтверждение", f"Применить твик:\n{tweak['name']}?"):
            return

        self.status.configure(text=f"▶ Выполняется: {tweak['name']}...")

        def worker():
            try:
                result = subprocess.run(["cmd", "/c", path], cwd=self.core.base_dir)
                ok = (result.returncode == 0)
            except Exception:
                ok = False
            self.root.after(0, lambda: self._done(tweak, ok))

        threading.Thread(target=worker, daemon=True).start()

    def _done(self, tweak, ok):
        if ok:
            self.status.configure(text=f"✅ Готово: {tweak['name']}")
            messagebox.showinfo("Готово",
                                f"✅ Твик «{tweak['name']}» применён!\n\n💡 Перезагрузи ПК, чтобы изменения вступили в силу.")
        else:
            self.status.configure(text=f"❌ Ошибка: {tweak['name']}")
            messagebox.showerror("Ошибка", f"Твик «{tweak['name']}» завершился с ошибкой.")

    def run(self):
        self.root.mainloop()


if __name__ == "__main__":
    app = KotiTweakerGUI()
    app.run()