# screens_game_menus.rpy

# ------------------------------------------------------------
#   ОБЩИЕ СТИЛИ СЛОТОВ СОХРАНЕНИЯ / ЗАГРУЗКИ
#   Экраны: screens_save.rpy, screens_load.rpy
#   «История»: screens_history.rpy
#   «Помощь»:  screens_help.rpy
#   «Об игре»: screens_about.rpy
#   «Настройки»: screens_preferences.rpy
# ------------------------------------------------------------

# ------------------------------------------------------------
#   СТИЛИ СЛОТОВ
# ------------------------------------------------------------

style slot_button is default:
    background Solid("#00000000")
    idle_background Solid("#00000000")
    hover_background Solid("#00000000")
    selected_background Solid("#00000000")
    selected_idle_background Solid("#00000000")
    selected_hover_background Solid("#00000000")
    insensitive_background Solid("#00000000")
    selected_insensitive_background Solid("#00000000")
    focus_mask None
    padding (15, 15, 15, 15)
    xsize gui.slot_button_width
    ysize gui.slot_button_height

style slot_button_text is default:
    size gui.slot_button_text_size
    color "#d8ceb8b0"
    hover_color "#e8dcc8"
    selected_color "#e8dcc8"
    selected_hover_color "#e8dcc8"
    insensitive_color "#d8ceb880"
    xalign 0.5
    text_align 0.5
    font "fonts/MakiSans.ttf"

style slot_time_text is slot_button_text
style slot_name_text is slot_button_text

# ------------------------------------------------------------
#   СТИЛИ СТРАНИЦ (на всякий случай)
# ------------------------------------------------------------

style page_label is gui_label
style page_label_text is gui_label_text
style page_button is gui_button
style page_button_text is gui_button_text

style page_label:
    xpadding 75
    ypadding 5
    xalign 0.5
style page_label_text:
    textalign 0.5
    layout "subtitle"
    hover_color gui.hover_color
style page_button:
    properties gui.button_properties("page_button")
style page_button_text:
    properties gui.text_properties("page_button")