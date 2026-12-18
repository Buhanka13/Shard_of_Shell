# screens_help.rpy

# ------------------------------------------------------------
#   ЭКРАН «ПОМОЩЬ» (СВОЙ МАКЕТ)
#   Левая панель: Главное меню, История, Вернуться, Выход.
#   «Вернуться» — на позиции b3 (там, где в «Истории» стоит
#   кнопка «Помощь», через которую обычно заходят сюда).
# ------------------------------------------------------------

init offset = 1

screen help():
    tag menu
    add "bg_help"
    default device = "keyboard"

    # ------------------------------------------------------------
    #   ЛЕВАЯ ПАНЕЛЬ
    # ------------------------------------------------------------
    vbox:
        xpos 60
        yalign 0.15
        spacing 20

        textbutton _("Главное меню") action MainMenu()           style "main_menu_button_2" text_style "main_menu_button_text_2"
        textbutton _("История")      action ShowMenu("history")  style "main_menu_button_1" text_style "main_menu_button_text_1"
        textbutton _("Вернуться")    action Return()             style "main_menu_button_3" text_style "main_menu_button_text_3"
        textbutton _("Выход")        action Quit(confirm=False)  style "main_menu_button_5" text_style "main_menu_button_text_5"

    # ------------------------------------------------------------
    #   ЗАГОЛОВОК
    # ------------------------------------------------------------
    text _("Помощь"):
        style "load_title"
        xalign 0.5
        ypos 80

    # ------------------------------------------------------------
    #   СОДЕРЖИМОЕ — ТАБЫ + СКРОЛЛ
    # ------------------------------------------------------------
    viewport:
        xpos 520
        ypos 170
        xsize 1380
        ysize 850
        scrollbars "vertical"
        mousewheel True
        draggable True
        pagekeys True
        yinitial 0.0

        vbox:
            xsize 1340
            spacing 23

            # ---- Табы выбора устройства ----
            hbox:
                spacing 12
                textbutton _("Клавиатура"):
                    action SetScreenVariable("device", "keyboard")
                    selected (device == "keyboard")
                    style "help_tab_btn"
                    text_style "help_tab_txt"
                textbutton _("Мышь"):
                    action SetScreenVariable("device", "mouse")
                    selected (device == "mouse")
                    style "help_tab_btn"
                    text_style "help_tab_txt"
                if GamepadExists():
                    textbutton _("Геймпад"):
                        action SetScreenVariable("device", "gamepad")
                        selected (device == "gamepad")
                        style "help_tab_btn"
                        text_style "help_tab_txt"

            null height 20

            # ---- Содержимое выбранного таба ----
            if device == "keyboard":
                use keyboard_help
            elif device == "mouse":
                use mouse_help
            elif device == "gamepad":
                use gamepad_help


# ============================================================
#   ТАБЫ ПОМОЩИ
# ============================================================

screen keyboard_help():
    vbox:
        spacing 18
        use help_row(_("Enter"),             _("Прохождение диалогов, активация интерфейса."))
        use help_row(_("Пробел"),            _("Прохождение диалогов без возможности делать выбор."))
        use help_row(_("Стрелки"),           _("Навигация по интерфейсу."))
        use help_row(_("Esc"),               _("Вход в игровое меню."))
        use help_row(_("Ctrl"),              _("Пропускает диалоги, пока зажат."))
        use help_row(_("Tab"),               _("Включает режим пропуска."))
        use help_row(_("Page Up"),           _("Откат назад по сюжету игры."))
        use help_row(_("Page Down"),         _("Откатывает предыдущее действие вперёд."))
        use help_row("H",                    _("Скрывает интерфейс пользователя."))
        use help_row("S",                    _("Делает снимок экрана."))
        use help_row("V",                    _("Включает поддерживаемый {a=https://www.renpy.org/l/voicing}синтезатор речи{/a}."))
        use help_row("Shift+A",              _("Открывает меню специальных возможностей."))


screen mouse_help():
    vbox:
        spacing 18
        use help_row(_("Левый клик"),        _("Прохождение диалогов, активация интерфейса."))
        use help_row(_("Клик колёсиком"),    _("Скрывает интерфейс пользователя."))
        use help_row(_("Правый клик"),       _("Вход в игровое меню."))
        use help_row(_("Колёсико вверх"),    _("Откат назад по сюжету игры."))
        use help_row(_("Колёсико вниз"),     _("Откатывает предыдущее действие вперёд."))


screen gamepad_help():
    vbox:
        spacing 18
        use help_row(_("Правый триггер\nA/Нижняя кнопка"), _("Прохождение диалогов, активация интерфейса."))
        use help_row(_("Левый Триггер\nЛевый Бампер"),     _("Откат назад по сюжету игры."))
        use help_row(_("Правый бампер"),                   _("Откатывает предыдущее действие вперёд."))
        use help_row(_("Крестовина, Стики"),               _("Навигация по интерфейсу."))
        use help_row(_("Старт, Гид, B/Правая кнопка"),     _("Вход в игровое меню."))
        use help_row(_("Y/Верхняя кнопка"),                _("Скрывает интерфейс пользователя."))
        textbutton _("Калибровка"):
            action GamepadCalibrate()
            style "help_tab_btn"
            text_style "help_tab_txt"


# ------------------------------------------------------------
#   Строка «клавиша — описание»
# ------------------------------------------------------------
screen help_row(key, desc):
    hbox:
        spacing 30
        label key style "help_label"
        text desc style "help_text"


# ============================================================
#   СТИЛИ ПОМОЩИ
# ============================================================

style help_tab_btn is default:
    background Solid("#00000000")
    idle_background Solid("#00000000")
    hover_background Solid("#00000000")
    selected_background Solid("#ffcc6630")
    selected_idle_background Solid("#ffcc6630")
    selected_hover_background Solid("#ffcc6650")
    focus_mask None
    padding (20, 12)
    xsize None

style help_tab_txt is default:
    size 30
    color "#a89880"
    hover_color "#e8dcc8"
    selected_color "#ffcc66"
    selected_idle_color "#ffcc66"
    selected_hover_color "#ffe0a0"
    font "fonts/MakiSans.ttf"
    outlines [(2, "#3a2e1f", 0, 0)]

style help_label is default:
    xsize 375
    right_padding 30

style help_label_text is default:
    size gui.text_size
    color "#ffcc66"
    font "fonts/MakiSans.ttf"
    xalign 1.0
    textalign 1.0
    outlines [(2, "#3a2e1f", 0, 0)]

style help_text is default:
    size gui.text_size
    color "#e8dcc8"
    font "fonts/MakiSans.ttf"
    outlines [(2, "#3a2e1f", 0, 0)]