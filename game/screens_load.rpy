# screens_load.rpy

# ------------------------------------------------------------
#   ЭКРАН ЗАГРУЗКИ (СВОЙ МАКЕТ)
# ------------------------------------------------------------

screen load():
    tag menu
    add "bg_load"

    default page_name_value = FilePageNameInputValue(
        pattern=_("{} страница"),
        auto=_("Автосохранения"),
        quick=_("Быстрые сохранения")
    )

    default hovered_slot = -1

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

        # «Вернуться» на месте кнопки «Загрузить»
        textbutton _("Вернуться") action Return() style "main_menu_button_1" text_style "main_menu_button_text_1"

        textbutton _("Настройки") action ShowMenu("preferences") style "main_menu_button_3" text_style "main_menu_button_text_3"

        if main_menu:
            textbutton _("Об игре")   action ShowMenu("about") style "main_menu_button_4" text_style "main_menu_button_text_4"
        else:
            textbutton _("Сохранить") action ShowMenu("save")  style "main_menu_button_4" text_style "main_menu_button_text_4"

        textbutton _("Выход") action Quit(confirm=False) style "main_menu_button_5" text_style "main_menu_button_text_5"

    # Заголовок
    text _("Загрузить"):
        style "load_title"
        xalign 0.5
        ypos 80

    # Переключатель страниц
    button:
        style "pnum_label"
        key_events True
        xalign 0.5
        ypos 150
        action page_name_value.Toggle()

        input:
            style "pnum_label_text"
            value page_name_value

    # Блок со слотами
    fixed:
        xpos 600
        ypos 220
        xsize 1260
        ysize 700

        grid gui.file_slot_cols gui.file_slot_rows:
            style_prefix "slot"
            xalign 0.5
            yalign 0.5
            spacing gui.slot_spacing

            for i in range(gui.file_slot_cols * gui.file_slot_rows):
                $ slot = i + 1
                fixed:
                    xysize (gui.slot_button_width, gui.slot_button_height)
                    button:
                        action FileAction(slot)
                        hovered SetScreenVariable("hovered_slot", slot)
                        unhovered SetScreenVariable("hovered_slot", -1)
                        xpos 0.5
                        ypos 0.5
                        at (slot_zoom_in if hovered_slot == slot else slot_zoom_out)
                        has vbox
                        add FileScreenshot(slot) xalign 0.5
                        text FileTime(slot, format=_("{#file_time}%A, %d %B %Y, %H:%M"), empty=_("Пустой слот")):
                            style "slot_time_text"
                        text FileSaveName(slot):
                            style "slot_name_text"
                        key "save_delete" action FileDelete(slot)

    # Кнопки страниц
    hbox:
        xalign 0.5
        ypos 900
        spacing 9

        textbutton _("<") action FilePagePrevious() style "pnum_button" text_style "pnum_button_text"
        key "save_page_prev" action FilePagePrevious()

        if config.has_autosave:
            textbutton _("{#auto_page}А") action FilePage("auto") style "pnum_button" text_style "pnum_button_text"
        if config.has_quicksave:
            textbutton _("{#quick_page}Б") action FilePage("quick") style "pnum_button" text_style "pnum_button_text"

        for page in range(1, 10):
            textbutton "[page]" action FilePage(page) style "pnum_button" text_style "pnum_button_text"

        textbutton _(">") action FilePageNext() style "pnum_button" text_style "pnum_button_text"
        key "save_page_next" action FilePageNext()