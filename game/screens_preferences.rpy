# screens_preferences.rpy

# ============================================================
#   ЛОГИКА
# ============================================================

init python:
    def toggle_instant_text():
        if preferences.text_cps == 0:
            restore = getattr(persistent, "_prev_text_cps", 30)
            if not restore:
                restore = 30
            preferences.text_cps = restore
        else:
            persistent._prev_text_cps = preferences.text_cps
            preferences.text_cps = 0

    def reset_preferences_custom():
        preferences.fullscreen = False

        preferences.skip_unseen = False
        preferences.skip_after_choices = False
        preferences.transitions = True

        preferences.text_cps = 50
        persistent._prev_text_cps = 50

        preferences.afm_time = 15

        preferences.set_volume("music", 0.5)
        preferences.set_volume("sound", 0.5)
        preferences.set_volume("voice", 0.5)

        preferences.set_mute("music", False)
        preferences.set_mute("sound", False)
        preferences.set_mute("voice", False)


# ============================================================
#   ЭКРАН НАСТРОЕК
# ============================================================

screen preferences():
    tag menu
    add "bg_preferences"

    # ------------------------------------------------------------
    #   ЛЕВАЯ ПАНЕЛЬ
    # ------------------------------------------------------------
    vbox:
        xpos 60
        yalign 0.15
        spacing 20

        if main_menu:
            textbutton _("Начать")       action Start()    style "main_menu_button_2" text_style "main_menu_button_text_2"
        else:
            textbutton _("Главное меню") action MainMenu() style "main_menu_button_2" text_style "main_menu_button_text_2"

        textbutton _("Загрузить") action ShowMenu("load") style "main_menu_button_1" text_style "main_menu_button_text_1"

        # «Вернуться» на месте кнопки «Настройки»
        textbutton _("Вернуться") action Return() style "main_menu_button_3" text_style "main_menu_button_text_3"

        if main_menu:
            textbutton _("Об игре")   action ShowMenu("about") style "main_menu_button_4" text_style "main_menu_button_text_4"
        else:
            textbutton _("Сохранить") action ShowMenu("save")  style "main_menu_button_4" text_style "main_menu_button_text_4"

        textbutton _("Выход") action Quit(confirm=False) style "main_menu_button_5" text_style "main_menu_button_text_5"

    # ------------------------------------------------------------
    #   ЗАГОЛОВОК
    # ------------------------------------------------------------
    text _("Настройки"):
        style "load_title"
        xalign 0.5
        ypos 80

    # ------------------------------------------------------------
    #   СОДЕРЖИМОЕ — ДВА СТОЛБЦА
    # ------------------------------------------------------------
    hbox:
        xpos 520
        ypos 200
        spacing 100

        vbox:
            xsize 580
            spacing 40

            vbox:
                label _("Режим экрана") style "pref_label"
                textbutton _("Оконный"):
                    action Preference("display", "window")
                    selected (not preferences.fullscreen)
                    style "pref_radio_btn"
                    text_style "pref_radio_txt"
                textbutton _("Полный"):
                    action Preference("display", "fullscreen")
                    selected preferences.fullscreen
                    style "pref_radio_btn"
                    text_style "pref_radio_txt"

            vbox:
                label _("Пропуск") style "pref_label"
                textbutton _("Всего текста"):
                    action Preference("skip", "toggle")
                    selected preferences.skip_unseen
                    style "pref_check_btn"
                    text_style "pref_check_txt"
                textbutton _("После выборов"):
                    action Preference("after choices", "toggle")
                    selected preferences.skip_after_choices
                    style "pref_check_btn"
                    text_style "pref_check_txt"
                textbutton _("Переходов"):
                    action Preference("transitions", "toggle")
                    selected preferences.transitions
                    style "pref_check_btn"
                    text_style "pref_check_txt"

            vbox:
                label _("Скорость текста") style "pref_label"
                vbox:
                    spacing 12
                    bar value Preference("text speed") style "pref_slider"
                    textbutton _("Мгновенно"):
                        action Function(toggle_instant_text)
                        selected (preferences.text_cps == 0)
                        style "pref_check_btn"
                        text_style "pref_check_txt"

            vbox:
                label _("Скорость авточтения") style "pref_label"
                bar value Preference("auto-forward time") style "pref_slider"

        vbox:
            xsize 580
            spacing 40

            vbox:
                label _("Громкость") style "pref_label"

                if config.has_music:
                    vbox:
                        spacing 8
                        text _("Музыка") style "pref_value_text"
                        bar value Preference("music volume") style "pref_slider"

                if config.has_sound:
                    vbox:
                        spacing 8
                        text _("Звуки") style "pref_value_text"
                        hbox:
                            spacing 20
                            bar value Preference("sound volume") style "pref_slider"
                            if config.sample_sound:
                                textbutton _("Тест"):
                                    action Play("sound", config.sample_sound)
                                    style "pref_check_btn"
                                    text_style "pref_check_txt"

                if config.has_voice:
                    vbox:
                        spacing 8
                        text _("Озвучка") style "pref_value_text"
                        hbox:
                            spacing 20
                            bar value Preference("voice volume") style "pref_slider"
                            if config.sample_voice:
                                textbutton _("Тест"):
                                    action Play("voice", config.sample_voice)
                                    style "pref_check_btn"
                                    text_style "pref_check_txt"

                if config.has_music or config.has_sound or config.has_voice:
                    textbutton _("Без звука"):
                        action Preference("all mute", "toggle")
                        style "pref_check_btn"
                        text_style "pref_check_txt"

            vbox:
                label _("Язык") style "pref_label"
                hbox:
                    spacing 15
                    text _("Текст:") style "pref_value_text"
                    text _("Русский") style "pref_value_accent"
                hbox:
                    spacing 15
                    text _("Озвучка:") style "pref_value_text"
                    text _("Нет") style "pref_value_accent"

            vbox:
                label _("Дополнительно") style "pref_label"
                textbutton _("Сбросить настройки"):
                    action Confirm(
                        _("Сбросить все настройки к стандартным?"),
                        Function(reset_preferences_custom)
                    )
                    style "pref_check_btn"
                    text_style "pref_check_txt"


# ============================================================
#   СТИЛИ НАСТРОЕК
# ============================================================

style pref_label is default:
    top_margin gui.pref_spacing
    bottom_margin 10

style pref_label_text is default:
    size 36
    color "#e8dcc8c0"
    font "fonts/MakiSans.ttf"
    outlines [(2, "#3a2e1f", 0, 0)]

style pref_value_text is default:
    size 30
    color "#a89880"
    font "fonts/MakiSans.ttf"
    outlines [(2, "#3a2e1f", 0, 0)]

style pref_value_accent is pref_value_text:
    color "#ffcc66"

style pref_radio_btn is default:
    background Solid("#00000000")
    idle_background Solid("#00000000")
    hover_background Solid("#00000000")
    selected_background Solid("#ffcc6630")
    selected_idle_background Solid("#ffcc6630")
    selected_hover_background Solid("#ffcc6650")
    insensitive_background Solid("#00000000")
    focus_mask None
    padding (18, 10)
    xsize 400

style pref_radio_txt is default:
    size 30
    color "#a89880"
    hover_color "#e8dcc8"
    selected_color "#ffcc66"
    selected_idle_color "#ffcc66"
    selected_hover_color "#ffe0a0"
    insensitive_color "#d8ceb880"
    font "fonts/MakiSans.ttf"
    xalign 0.0
    text_align 0.0
    outlines [(2, "#3a2e1f", 0, 0)]

style pref_check_btn is pref_radio_btn
style pref_check_txt is pref_radio_txt

style pref_slider is default:
    xsize 500
    ysize 28
    left_bar Solid("#ffcc66")
    right_bar Solid("#3a2e1f")
    thumb Solid("#e8dcc8", xysize=(18, 28))
    thumb_offset 9
    bar_vertical False
    bar_invert False