# screens_history.rpy
# ------------------------------------------------------------
# ИСТОРИЯ ДИАЛОГОВ
# Использует постоянный журнал persistent.shard_dialogue_history.
# Доступен из игрового меню и из главного меню.
# ------------------------------------------------------------

screen history():
    tag menu
    modal True
    predict False

    $ history_entries = getattr(persistent, "shard_dialogue_history", None) or []

    add "bg_history"

    text _("История диалогов"):
        style "load_title"
        xalign 0.5
        ypos 65

    # Ровно три кнопки, как просил пользователь.
    vbox:
        xpos 60
        yalign 0.35
        spacing 22

        textbutton _("В главное меню"):
            action MainMenu()
            style "main_menu_button_1"
            text_style "main_menu_button_text_1"

        textbutton _("Вернуться"):
            action Return()
            style "main_menu_button_2"
            text_style "main_menu_button_text_2"

        textbutton _("Выйти"):
            action Quit(confirm=False)
            style "main_menu_button_3"
            text_style "main_menu_button_text_3"

    frame:
        xpos 520
        ypos 160
        xsize 1340
        ysize 850
        background Solid("#17130fdd")
        padding (28, 24)

        viewport:
            xfill True
            yfill True
            scrollbars "vertical"
            mousewheel True
            draggable True
            pagekeys True
            yinitial 1.0

            vbox:
                xfill True
                spacing 18

                for h in history_entries:
                    frame:
                        xfill True
                        background Solid("#00000055")
                        padding (18, 14)

                        vbox:
                            xfill True
                            spacing 6

                            if h.get("who"):
                                text h.get("who", ""):
                                    font "fonts/MakiSans.ttf"
                                    size 25
                                    color h.get("color", "#e8c98d")
                                    outlines [(1, "#241b12", 0, 0)]
                                    substitute False

                            $ history_text = renpy.filter_text_tags(
                                h.get("what", ""),
                                allow=("alt", "noalt", "rt", "rb", "art")
                            )

                            text history_text:
                                font "fonts/MakiSans.ttf"
                                size 23
                                color "#e8dcc8"
                                xfill True
                                substitute False

                if not history_entries:
                    text _("История пока пуста. Пройдите несколько диалогов, и реплики появятся здесь."):
                        font "fonts/MakiSans.ttf"
                        size 28
                        color "#d8ceb8"
                        xalign 0.5
                        text_align 0.5
                        xfill True

    # Небольшой счётчик помогает сразу понять, записываются ли реплики.
    text _("Записано реплик: [len(history_entries)]"):
        font "fonts/MakiSans.ttf"
        size 18
        color "#d8ceb8"
        xalign 0.97
        yalign 0.97
