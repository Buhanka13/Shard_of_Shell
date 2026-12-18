# screens_quick_menu.rpy

# ------------------------------------------------------------
#   БЫСТРОЕ МЕНЮ
#   Иконки по бокам диалогового окна (десктоп)
#   + горизонтальная панель (touch-устройства)
# ------------------------------------------------------------

screen quick_menu():
    zorder 100
    if quick_menu:
        if renpy.variant("touch"):
            # Мобильная версия — горизонтальная панель
            hbox:
                style "quick_menu"
                style_prefix "quick"
                textbutton _("Назад") action Rollback()
                textbutton _("Пропуск") action Skip() alternate Skip(fast=True, confirm=True)
                textbutton _("Авто") action Preference("auto-forward", "toggle")
                textbutton _("Меню") action ShowMenu()
        else:
            # Десктопная версия — иконки по бокам

            # Левая колонка (навигация)
            vbox:
                xpos 10
                ypos 840
                spacing 10

                imagebutton:
                    idle Transform("gui/quick/quick_rollback.png", xsize=80, ysize=80)
                    hover Transform("gui/quick/quick_rollback.png", xsize=80, ysize=80)
                    xsize 80
                    ysize 80
                    action Rollback()

                imagebutton:
                    idle Transform("gui/quick/quick_history.png", xsize=80, ysize=80)
                    hover Transform("gui/quick/quick_history.png", xsize=80, ysize=80)
                    xsize 80
                    ysize 80
                    action ShowMenu('history')

            # Левая колонка (продолжение)
            vbox:
                xpos 100
                ypos 795
                spacing 10
                imagebutton:
                    idle Transform("gui/quick/quick_skip.png", xsize=80, ysize=80)
                    hover Transform("gui/quick/quick_skip.png", xsize=80, ysize=80)
                    xsize 80
                    ysize 80
                    action Skip()

                imagebutton:
                    idle Transform("gui/quick/quick_auto.png", xsize=80, ysize=80)
                    hover Transform("gui/quick/quick_auto.png", xsize=80, ysize=80)
                    xsize 80
                    ysize 80
                    action Preference("auto-forward", "toggle")

                imagebutton:
                    idle Transform("gui/quick/quick_hide.png", xsize=80, ysize=80)
                    hover Transform("gui/quick/quick_hide.png", xsize=80, ysize=80)
                    xsize 80
                    ysize 80
                    action HideInterface()

            # Правая колонка (сохранения и настройки)
            vbox:
                xpos 1740
                ypos 795
                spacing 10

                imagebutton:
                    idle Transform("gui/quick/quick_save.png", xsize=80, ysize=80)
                    hover Transform("gui/quick/quick_save.png", xsize=80, ysize=80)
                    xsize 80
                    ysize 80
                    action ShowMenu('save')

                imagebutton:
                    idle Transform("gui/quick/quick_load.png", xsize=80, ysize=80)
                    hover Transform("gui/quick/quick_load.png", xsize=80, ysize=80)
                    xsize 80
                    ysize 80
                    action ShowMenu('load')

                imagebutton:
                    idle Transform("gui/quick/quick_qsave.png", xsize=80, ysize=80)
                    hover Transform("gui/quick/quick_qsave.png", xsize=80, ysize=80)
                    xsize 80
                    ysize 80
                    action QuickSave()

            # Правая колонка (продолжение)
            vbox:
                xpos 1830
                ypos 840
                spacing 10

                imagebutton:
                    idle Transform("gui/quick/quick_qload.png", xsize=80, ysize=80)
                    hover Transform("gui/quick/quick_qload.png", xsize=80, ysize=80)
                    xsize 80
                    ysize 80
                    action QuickLoad()

                imagebutton:
                    idle Transform("gui/quick/quick_settings.png", xsize=80, ysize=80)
                    hover Transform("gui/quick/quick_settings.png", xsize=80, ysize=80)
                    xsize 80
                    ysize 80
                    action ShowMenu('preferences')

init python:
    config.overlay_screens.append("quick_menu")

default quick_menu = True

style quick_menu is vbox
style quick_menu:
    spacing 10