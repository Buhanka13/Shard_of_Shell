# screens_about.rpy

# ------------------------------------------------------------
#   ЭКРАН «ОБ ИГРЕ» СО СКРОЛЛОМ
#   init offset = 1 — грузится ПОСЛЕ screens_game_menus.rpy,
#   поэтому побеждает любой дубликат с тем же именем экрана.
# ------------------------------------------------------------

init offset = 1

screen about():
    tag menu
    modal True
    add "bg_about"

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

        textbutton _("Настройки") action ShowMenu("preferences") style "main_menu_button_3" text_style "main_menu_button_text_3"

        # «Вернуться» на месте кнопки «Об игре»
        textbutton _("Вернуться") action Return() style "main_menu_button_4" text_style "main_menu_button_text_4"

        textbutton _("Выход") action Quit(confirm=False) style "main_menu_button_5" text_style "main_menu_button_text_5"

    # ------------------------------------------------------------
    #   ЗАГОЛОВОК
    # ------------------------------------------------------------
    text _("Об игре"):
        style "load_title"
        xalign 0.5
        ypos 80

    # ------------------------------------------------------------
    #   СКРОЛЛЯЩИЙСЯ ТЕКСТ
    # ------------------------------------------------------------
    viewport:
        xpos 520
        ypos 170
        xsize 1100
        ysize 850
        scrollbars "vertical"
        mousewheel True
        draggable True
        pagekeys True
        yinitial 0.0
        style_prefix "about"

        vbox:
            xsize 1040
            spacing 22

            text "[config.name]" style "about_title"
            text _("Версия [config.version]") style "about_version"
            null height 10
            text _("""
«Shard of Shell» — визуальная новелла о детстве, которое закончилось слишком рано.

Остров Детей Прибоя был домом, где мёд тек сам, а море пело колыбельные.
Миэль, девочка с серебристыми волосами и золотыми глазами, знала каждый камень и каждую песню.
Но однажды утром на горизонте появились чёрные паруса — и жизнь раскололась на «до» и «после».

Это история о страхе, который учит быть незаметной.
О памяти, которая держит сильнее цепей.
И о выборе, который остаётся даже тогда, когда кажется, что выбора нет.

Глава 1 — «Остров, где мёд тек сам»:
• открытое исследование острова
• 14 квестов, раскрывающих жизнь племени
• тёплые диалоги с семьёй и соседями
• несколько концовок, влияющих на дальнейший путь Миэль

Спасибо, что разделяете этот путь.
""") style "about_body"


# ============================================================
#   СТИЛИ ТЕКСТА
# ============================================================

style about_title is default:
    size 60
    color "#ffcc66"
    font "fonts/MakiSans.ttf"
    xalign 0.0
    text_align 0.0
    outlines [(3, "#3a2e1f", 0, 0)]

style about_version is default:
    size 28
    color "#a89880"
    font "fonts/MakiSans.ttf"
    xalign 0.0
    text_align 0.0
    outlines [(2, "#3a2e1f", 0, 0)]

style about_body is default:
    size 28
    color "#e8dcc8c0"
    font "fonts/MakiSans.ttf"
    xalign 0.0
    text_align 0.0
    line_spacing 8
    outlines [(2, "#3a2e1f", 0, 0)]


# ============================================================
#   КАСТОМНЫЙ СКРОЛЛБАР
# ============================================================

style about_vscrollbar:
    xsize 12
    base_bar Solid("#3a2e1f80")
    thumb Solid("#8a7a5c")
    unscrollable "hide"

style about_vscrollbar_thumb:
    xsize 12
    yminimum 40
    background Solid("#8a7a5c")