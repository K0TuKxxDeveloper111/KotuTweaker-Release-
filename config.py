# config.py — Конфигурация KotiTweaker v1.4.0

TWEAKS_CONFIG = {
    "explorer_desktop": {
        "name": "Проводник и Рабочий стол",
        "description": "Внешний вид проводника и рабочего стола",
        "tweaks": [
            {"id": "exp_hidden", "name": "Показывать скрытые файлы и папки", "type": "toggle", "script": "scripts/explorer/hidden_files.bat"},
            {"id": "exp_ext", "name": "Показывать расширения файлов", "type": "toggle", "script": "scripts/explorer/file_extensions.bat"},
            {"id": "exp_thispc", "name": "Открывать «Этот ПК» вместо «Главная»", "type": "toggle", "script": "scripts/explorer/launch_thispc.bat"},
            {"id": "exp_gallery", "name": "Скрыть раздел «Галерея»", "type": "toggle", "script": "scripts/explorer/gallery.bat"},
            {"id": "exp_icon", "name": "Показывать иконку «Этот ПК» на рабочем столе", "type": "toggle", "script": "scripts/explorer/thispc_icon.bat"},
            {"id": "exp_lnk", "name": "Убрать окончание «-Ярлык» у новых ярлыков", "type": "toggle", "script": "scripts/explorer/shortcut_suffix.bat"},
            {"id": "exp_classic_context", "name": "Классическое контекстное меню", "description": "Полное меню как в Windows 10", "script": "scripts/explorer/classic.context.bat", "revert_script": "scripts/explorer/reset.context.bat", "requires_admin": True},
            {"id": "exp_reset_context", "name": "Стандартное контекстное меню", "description": "Упрощённое меню Windows 11", "script": "scripts/explorer/reset.context.bat", "requires_admin": True},
        ],
    },

    "quick_setup": {
        "name": "Быстрая настройка Windows",
        "description": "Популярные настройки для быстрой оптимизации",
        "tweaks": [
            {"id": "qs_disable_update", "name": "Отключить Windows Update", "description": "Полностью отключает центр обновлений", "script": "scripts/system/disable_update.bat", "requires_admin": True, "warning": "Обновления безопасности не будут устанавливаться!"},
            {"id": "qs_clear_cache", "name": "Очистить кэш Windows Update", "description": "Освобождает до 60 ГБ", "script": "scripts/system/clear_cache.bat", "requires_admin": True},
        ],
    },

    "system_restore": {
        "name": "Система и восстановление",
        "description": "Восстановление, проверка и защита системы",
        "tweaks": [
            {"id": "sys_restore_point", "name": "Создать точку восстановления", "description": "Точка восстановления системы перед изменениями", "script": "scripts/system/create_restore_point.bat", "requires_admin": True},
            {"id": "sys_sfc", "name": "Восстановить систему с помощью SFC", "description": "sfc /scannow — проверка и восстановление системных файлов", "script": "scripts/system/sfc_scan.bat", "requires_admin": True},
            {"id": "sys_dism", "name": "Восстановить систему с помощью DISM", "description": "DISM RestoreHealth — восстановление образа Windows", "script": "scripts/system/dism_restore.bat", "requires_admin": True},
            {"id": "sys_chkdsk", "name": "Проверить диск (chkdsk)", "description": "chkdsk C: /f /r — проверка и исправление ошибок диска", "script": "scripts/system/chkdsk.bat", "requires_admin": True, "warning": "Проверка может занять много времени! Если диск занят — проверка пройдёт при перезагрузке."},
            {"id": "sys_temp", "name": "Очистить папку TEMP", "description": "Удаляет временные файлы пользователя и системы", "script": "scripts/system/clean_temp.bat", "requires_admin": True},
            {"id": "sys_hiber", "name": "Гибернация", "description": "Вкл — включает гибернацию, Выкл — отключает", "type": "toggle", "script": "scripts/system/hibernate.bat", "requires_admin": True},
            {"id": "sys_sticky", "name": "Отключить залипание клавиш", "description": "Убирает всплывающее окно при 5 нажатиях Shift", "type": "toggle", "script": "scripts/system/sticky_keys.bat"},
            {"id": "sys_mi", "name": "Отключить изоляцию ядра (целостность памяти)", "description": "Memory Integrity — может мешать некоторым драйверам", "type": "toggle", "script": "scripts/system/memory_integrity.bat", "requires_admin": True, "warning": "Снижает уровень защиты системы!"},
            {"id": "sys_uac", "name": "Отключить контроль учётных записей (UAC)", "description": "Полностью отключает UAC", "type": "toggle", "script": "scripts/system/uac_toggle.bat", "requires_admin": True, "warning": "ОПАСНО! Система становится уязвимой, UWP-приложения могут сломаться!"},
            {"id": "sys_ss", "name": "Отключить SmartScreen", "description": "Убирает проверку загружаемых файлов", "type": "toggle", "script": "scripts/system/smartscreen.bat", "requires_admin": True, "warning": "Снижает уровень защиты!"},
            {"id": "sys_sleep", "name": "Отключить таймер сна и отключения дисплея", "description": "Экран и сон больше не отключаются сами", "type": "toggle", "script": "scripts/system/sleep_timer.bat"},
            {"id": "sys_bing", "name": "Отключить онлайн-поиск через Bing", "description": "Поиск в меню Пуск работает только локально", "type": "toggle", "script": "scripts/system/bing_search.bat"},
        ],
    },

    "performance": {
        "name": "Производительность",
        "description": "Оптимизация системы для максимальной скорости",
        "tweaks": [
            {"id": "perf_gaming", "name": "Игровой режим (включить всё)", "description": "Разом: VBS off, Game Bar off, телеметрия off, службы off", "script": "scripts/performance/gaming_mode.bat", "revert_script": "scripts/performance/gaming_mode_revert.bat", "requires_admin": True, "warning": "Снижает уровень защиты!"},
            {"id": "perf_services", "name": "Оптимизировать службы", "description": "Отключает ненужные службы", "script": "scripts/performance/optimize_services.bat", "requires_admin": True, "warning": "Некоторые службы могут понадобиться!"},
            {"id": "adv_vbs", "name": "Отключить VBS", "description": "Прибавка к FPS в играх", "script": "scripts/advanced/disable_vbs.bat", "revert_script": "scripts/advanced/enable_vbs.bat", "requires_admin": True, "warning": "Снижает уровень защиты!"},
            {"id": "adv_vbs_on", "name": "Включить VBS", "description": "Возвращает виртуализацию безопасности и целостность памяти", "script": "scripts/advanced/enable_vbs.bat", "requires_admin": True},
            {"id": "adv_indexing", "name": "Отключить индексирование дисков", "description": "Диски меньше нагружаются", "script": "scripts/advanced/disable_indexing.bat", "revert_script": "scripts/advanced/enable_indexing.bat", "requires_admin": True, "warning": "Поиск в Пуске и Проводнике станет медленнее!"},
            {"id": "adv_indexing_on", "name": "Включить индексирование дисков", "description": "Возвращает службу Windows Search и быстрый поиск", "script": "scripts/advanced/enable_indexing.bat", "requires_admin": True},
        ],
    },

    "privacy": {
        "name": "Конфиденциальность",
        "description": "Приватность и отключение телеметрии",
        "tweaks": [
            {"id": "priv_telemetry", "name": "Отключить телеметрию", "description": "Запрещает отправку данных в Microsoft", "script": "scripts/privacy/disable_telemetry.bat", "requires_admin": True},
        ],
    },

    "cleaning": {
        "name": "Очистка и восстановление",
        "description": "Мусор, кэши, корзина",
        "tweaks": [
            {"id": "clean_junk", "name": "Полная очистка мусора", "description": "Temp, Prefetch, корзина, миниатюры", "script": "scripts/system/clean_junk.bat", "requires_admin": True},
        ],
    },

    "apps": {
        "name": "Удаление приложений",
        "description": "Встроенный софт и Edge",
        "tweaks": [
            {"id": "app_uwp", "name": "Удалить UWP-приложения", "description": "Убирает приложения-балласт", "script": "scripts/apps/remove_uwp.bat", "requires_admin": True, "warning": "Нельзя вернуть без сброса Windows!"},
            {"id": "app_edge", "name": "Удалить Microsoft Edge", "description": "Полностью удаляет браузер", "script": "scripts/apps/remove_edge.bat", "requires_admin": True, "warning": "Некоторые компоненты Windows могут требовать Edge!"},
        ],
    },


    "network": {
        "name": "Сеть и DNS",
        "description": "Смена DNS-серверов",
        "tweaks": [
            {"id": "dns_cloudflare", "name": "DNS: Cloudflare (1.1.1.1)", "description": "Быстрый и приватный DNS", "script": "scripts/network/dns_cloudflare.bat", "requires_admin": True},
            {"id": "dns_google", "name": "DNS: Google (8.8.8.8)", "description": "Надёжный DNS от Google", "script": "scripts/network/dns_google.bat", "requires_admin": True},
            {"id": "dns_adguard", "name": "DNS: AdGuard (блокировка рекламы)", "description": "Блокирует рекламу на уровне DNS", "script": "scripts/network/dns_adguard.bat", "requires_admin": True},
            {"id": "dns_auto", "name": "DNS: Автоматически (от провайдера)", "description": "Сбросить DNS на автоматический", "script": "scripts/network/dns_auto.bat", "requires_admin": True},
        ],
    },


    "defender": {
        "name": "Защитник Windows",
        "description": "Управление встроенным антивирусом",
        "tweaks": [
            {"id": "def_status", "name": "Статус Defender", "description": "Показывает что включено и защищён ли Tamper Protection", "script": "scripts/defender/defender_status.bat", "requires_admin": True},
            {"id": "def_off", "name": "Отключить Defender", "description": "Realtime, облако, отправка образцов, сканирование по расписанию", "script": "scripts/defender/disable_defender.bat", "revert_script": "scripts/defender/enable_defender.bat", "requires_admin": True, "warning": "ОПАСНО! Система остаётся без активной защиты. Сначала выключи «Защиту от подделки» вручную, иначе твик не сработает."},
            {"id": "def_on", "name": "Включить Defender", "description": "Возвращает все компоненты защиты", "script": "scripts/defender/enable_defender.bat", "requires_admin": True},
        ],
    },

    "advanced": {
        "name": "Продвинутые настройки",
        "description": "Опасные и редко используемые функции",
        "tweaks": [
            {"id": "adv_pagefile", "name": "Отключить файл подкачки", "description": "Освобождает место на диске", "script": "scripts/advanced/disable_pagefile.bat", "requires_admin": True, "warning": "При малом ОЗУ возможны вылеты!"},
            {"id": "adv_boot", "name": "Старый загрузчик системы", "description": "Меню загрузки Windows 7", "script": "scripts/advanced/old_bootloader.bat", "requires_admin": True},
            {"id": "adv_ttl", "name": "Обход ограничений раздачи интернета", "description": "Меняет TTL", "script": "scripts/advanced/unlock_tethering.bat", "requires_admin": True},
        ],
    },
}

APP_INFO = {
    "name": "KotiTweaker",
    "version": "1.8.0",
    "author": "Kotukxx",
    "description": "Инструмент для настройки и оптимизации Windows",
}
