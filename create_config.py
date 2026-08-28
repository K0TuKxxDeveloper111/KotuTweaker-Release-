# create_config.py — записывает правильный config.py
# Запуск: python create_config.py

CONFIG = r'''# config.py — Конфигурация KotiTweaker

TWEAKS_CONFIG = {
    "quick_setup": {
        "name": "Быстрая настройка Windows",
        "description": "Популярные настройки для быстрой оптимизации",
        "tweaks": [
            {
                "id": "qs_disable_update",
                "name": "Отключить Windows Update",
                "description": "Полностью отключает центр обновлений Windows",
                "script": "scripts/system/disable_update.bat",
                "requires_admin": True,
                "warning": "После отключения обновления безопасности не будут устанавливаться автоматически!",
            },
            {
                "id": "qs_clear_cache",
                "name": "Очистить кэш Windows Update",
                "description": "Удаляет временные файлы обновлений (освобождает до 60 ГБ)",
                "script": "scripts/system/clear_cache.bat",
                "requires_admin": True,
            },
        ],
    },
    "explorer": {
        "name": "Проводник",
        "description": "Настройки внешнего вида и поведения проводника",
        "tweaks": [
            {
                "id": "exp_classic_context",
                "name": "Классическое контекстное меню",
                "description": "Включает полное контекстное меню, как в Windows 10",
                "script": "scripts/explorer/classic.context.bat",
                "requires_admin": True,
            },
            {
                "id": "exp_reset_context",
                "name": "Стандартное контекстное меню",
                "description": "Возвращает упрощённое меню, как в Windows 11",
                "script": "scripts/explorer/reset.context.bat",
                "requires_admin": True,
            },
        ],
    },
    "performance": {
        "name": "Производительность",
        "description": "Оптимизация системы для максимальной скорости",
        "tweaks": [
            {
                "id": "perf_optimize_services",
                "name": "Оптимизировать службы",
                "description": "Отключает ненужные службы для экономии ресурсов",
                "script": "scripts/performance/optimize_services.bat",
                "requires_admin": True,
                "warning": "Некоторые службы могут потребоваться для работы определённых программ!",
            },
        ],
    },
    "privacy": {
        "name": "Конфиденциальность",
        "description": "Настройки приватности и отключение телеметрии",
        "tweaks": [
            {
                "id": "priv_disable_telemetry",
                "name": "Отключить телеметрию",
                "description": "Запрещает отправку диагностических данных в Microsoft",
                "script": "scripts/privacy/disable_telemetry.bat",
                "requires_admin": True,
            },
        ],
    },
    "cleaning": {
        "name": "Очистка и восстановление",
        "description": "Мусор, кэши, корзина",
        "tweaks": [
            {
                "id": "clean_junk",
                "name": "Полная очистка мусора",
                "description": "Temp, Prefetch, корзина, миниатюры, кэш обновлений",
                "script": "scripts/system/clean_junk.bat",
                "requires_admin": True,
            },
        ],
    },
    "apps": {
        "name": "Удаление приложений",
        "description": "Удаление встроенного софта и Edge",
        "tweaks": [
            {
                "id": "app_uwp",
                "name": "Удалить UWP-приложения",
                "description": "Убирает стандартные приложения-балласт от Microsoft",
                "script": "scripts/apps/remove_uwp.bat",
                "requires_admin": True,
                "warning": "Удалённые приложения нельзя вернуть без сброса Windows!",
            },
            {
                "id": "app_edge",
                "name": "Удалить Microsoft Edge",
                "description": "Полностью удаляет браузер Edge из системы",
                "script": "scripts/apps/remove_edge.bat",
                "requires_admin": True,
                "warning": "Edge будет удалён. Некоторые компоненты Windows могут его требовать!",
            },
        ],
    },
    "advanced": {
        "name": "Продвинутые настройки",
        "description": "Опасные и редко используемые функции",
        "tweaks": [
            {
                "id": "adv_vbs",
                "name": "Отключить VBS",
                "description": "Отключает Virtualization-Based Security (прибавка к FPS в играх)",
                "script": "scripts/advanced/disable_vbs.bat",
                "requires_admin": True,
                "warning": "Снижает уровень защиты системы!",
            },
            {
                "id": "adv_pagefile",
                "name": "Отключить файл подкачки",
                "description": "Полностью отключает pagefile.sys (освобождает место на диске)",
                "script": "scripts/advanced/disable_pagefile.bat",
                "requires_admin": True,
                "warning": "При малом объёме ОЗУ игры и программы могут вылетать!",
            },
            {
                "id": "adv_indexing",
                "name": "Отключить индексирование дисков",
                "description": "Останавливает службу Windows Search — диски меньше нагружаются",
                "script": "scripts/advanced/disable_indexing.bat",
                "requires_admin": True,
            },
            {
                "id": "adv_bootloader",
                "name": "Старый загрузчик системы",
                "description": "Включает классическое меню загрузки Windows 7",
                "script": "scripts/advanced/old_bootloader.bat",
                "requires_admin": True,
            },
            {
                "id": "adv_tethering",
                "name": "Обход ограничений раздачи интернета",
                "description": "Меняет TTL — оператор не видит, что ты раздаёшь интернет",
                "script": "scripts/advanced/unlock_tethering.bat",
                "requires_admin": True,
            },
            {
                "id": "adv_uac",
                "name": "Отключить UAC",
                "description": "Полностью отключает контроль учётных записей",
                "script": "scripts/advanced/disable_uac.bat",
                "requires_admin": True,
                "warning": "ОПАСНО! Без UAC система уязвима, а UWP-приложения могут перестать работать!",
            },
        ],
    },
}

APP_INFO = {
    "name": "KotiTweaker",
    "version": "1.0.0",
    "author": "Твоё Имя",
    "description": "Инструмент для настройки и оптимизации Windows",
}
'''

with open("config.py", "w", encoding="utf-8") as f:
    f.write(CONFIG)
print("✅ config.py перезаписан!")
print("🚀 Теперь запусти: python kotitweaker_gui.py")