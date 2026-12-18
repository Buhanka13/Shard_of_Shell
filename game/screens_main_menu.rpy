# screens_main_menu.rpy

# ------------------------------------------------------------
#   ГЛАВНОЕ МЕНЮ И НАВИГАЦИЯ
# ------------------------------------------------------------

screen navigation():
    vbox:
        style_prefix "navigation"
        xalign 0.5
        yalign 0.5
        spacing gui.navigation_spacing

        if main_menu:
            textbutton _("Начать") action Start() style "main_menu_button_1" text_style "main_menu_button_text_1"
            textbutton _("Загрузить") action ShowMenu("load") style "main_menu_button_2" text_style "main_menu_button_text_2"
            textbutton _("Настройки") action ShowMenu("preferences") style "main_menu_button_3" text_style "main_menu_button_text_3"
            textbutton _("Об игре") action ShowMenu("about") style "main_menu_button_4" text_style "main_menu_button_text_4"
            textbutton _("Выход") action Quit(confirm=False) style "main_menu_button_5" text_style "main_menu_button_text_5"
        else:
            textbutton _("История") action ShowMenu("history")
            textbutton _("Сохранить") action ShowMenu("save")
            textbutton _("Загрузить") action ShowMenu("load")
            textbutton _("Настройки") action ShowMenu("preferences")
            textbutton _("Главное меню") action MainMenu()
            textbutton _("Об игре") action ShowMenu("about")
            if renpy.variant("pc") or (renpy.variant("web") and not renpy.variant("mobile")):
                textbutton _("Помощь") action ShowMenu("help")
            if renpy.variant("pc"):
                textbutton _("Выход") action Quit(confirm=False)

style navigation_button is gui_button
style navigation_button_text is gui_button_text

style navigation_button:
    size_group "navigation"
    properties gui.button_properties("navigation_button")

style navigation_button_text:
    properties gui.text_properties("navigation_button")

screen main_menu():
    tag menu
    add gui.main_menu_background
    use navigation

    if gui.show_name:
        add "main_menu_frame_bg" pos (1430, 123)
        vbox:
            xpos 1517
            ypos 225
            xsize 290
            ysize 520
            null height 20
            vbox:
                xalign 0.4
                spacing 5
                text "[config.name!t]" style "main_menu_title"
                text "[config.version]" style "main_menu_version"
            null height 20
            viewport:
                style_prefix "news"
                xsize 250
                ysize 520
                scrollbars "vertical"
                mousewheel True
                draggable True
                vbox:
                    xalign 0.6
                    xsize 240
                    spacing 30
                    text _("Новости") style "main_menu_news_title"
                    text _("Здесь будет первая новость.") style "main_menu_news_text"
                    text _("Вторая новость: добавлены новые квесты.") style "main_menu_news_text"

style main_menu_frame is empty
style main_menu_vbox is vbox
style main_menu_text is gui_text
style main_menu_title is main_menu_text
style main_menu_version is main_menu_text

style main_menu_frame:
    xsize 420
    yfill True
    background "gui/overlay/main_menu.png"

style main_menu_vbox:
    xpos 1450
    ypos 123
    xsize 410
    ysize 813
    padding (20, 20, 20, 20)

style main_menu_text:
    properties gui.text_properties("main_menu", accent=True)

style main_menu_title:
    properties gui.text_properties("title")
    size 50
    color "#e8dcc8c0"
    font "fonts/MakiSans.ttf"
    xalign 0.5
    text_align 0.5
    outlines [(2, "#3a2e1f", 0, 0)]

style main_menu_version:
    properties gui.text_properties("version")
    size 30
    color "#d8ceb8b0"
    font "fonts/MakiSans.ttf"
    xalign 0.5
    text_align 0.5

style main_menu_news_title:
    size 42
    color "#e8dcc8c0"
    font "fonts/MakiSans.ttf"
    xalign 0.5
    outlines [(2, "#3a2e1f", 0, 0)]

style main_menu_news_text:
    size 24
    color "#d0c8b8b0"
    font "fonts/MakiSans.ttf"
    xalign 0.5
    text_align 0.5
    line_spacing 8

style news_vscrollbar:
    xsize 10
    base_bar None
    thumb Solid("#8a7a5c")
    unscrollable "hide"

style news_vscrollbar_thumb:
    xsize 18
    yminimum 30
    background Solid("#8a7a5c")

# Стили кнопок главного меню
style main_menu_button_1:
    xsize 400
    ysize 100
    background Transform("gui/button/b1.png", xsize=400, ysize=100, fit="fill")
    hover_background Transform("gui/button/b1.png", xsize=400, ysize=100, fit="fill")
    padding (20, 10)

style main_menu_button_2:
    xsize 400
    ysize 100
    background Transform("gui/button/b2.png", xsize=400, ysize=100, fit="fill")
    hover_background Transform("gui/button/b2.png", xsize=400, ysize=100, fit="fill")
    padding (20, 10)

style main_menu_button_3:
    xsize 400
    ysize 100
    background Transform("gui/button/b3.png", xsize=400, ysize=100, fit="fill")
    hover_background Transform("gui/button/b3.png", xsize=400, ysize=100, fit="fill")
    padding (20, 10)

style main_menu_button_4:
    xsize 400
    ysize 100
    background Transform("gui/button/b4.png", xsize=400, ysize=100, fit="fill")
    hover_background Transform("gui/button/b4.png", xsize=400, ysize=100, fit="fill")
    padding (20, 10)

style main_menu_button_5:
    xsize 400
    ysize 100
    background Transform("gui/button/b5.png", xsize=400, ysize=100, fit="fill")
    hover_background Transform("gui/button/b5.png", xsize=400, ysize=100, fit="fill")
    padding (20, 10)

style main_menu_button_text_1:
    size 36
    color "#e8dcc8"
    hover_color "#b8b0a0"
    xalign 0.5
    yalign 0.8
    font "fonts/MakiSans.ttf"
    outlines [(2, "#3a2e1f", 0, 0)]

style main_menu_button_text_2:
    size 36
    color "#e8dcc8"
    hover_color "#b8b0a0"
    xalign 0.5
    yalign 0.5
    font "fonts/MakiSans.ttf"
    outlines [(2, "#3a2e1f", 0, 0)]

style main_menu_button_text_3:
    size 36
    color "#e8dcc8"
    hover_color "#b8b0a0"
    xalign 0.5
    yalign 0.6
    font "fonts/MakiSans.ttf"
    outlines [(2, "#3a2e1f", 0, 0)]

style main_menu_button_text_4:
    size 36
    color "#e8dcc8"
    hover_color "#b8b0a0"
    xalign 0.5
    yalign 0.6
    font "fonts/MakiSans.ttf"
    outlines [(2, "#3a2e1f", 0, 0)]

style main_menu_button_text_5:
    size 36
    color "#e8dcc8"
    hover_color "#b8b0a0"
    xalign 0.5
    yalign 0.6
    font "fonts/MakiSans.ttf"
    outlines [(2, "#3a2e1f", 0, 0)]