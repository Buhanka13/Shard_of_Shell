# screens_styles_common.rpy

# ------------------------------------------------------------
#   СТИЛИ ЭКРАНА ЗАГРУЗКИ / СОХРАНЕНИЯ
# ------------------------------------------------------------

init offset = -1

# ------------------------------------------------------------
#   ОКНО ДИАЛОГА
# ------------------------------------------------------------

style window is default

style window:
    xalign 0.5
    yalign 1.0
    yoffset -30
    xsize 1540
    ysize 250
    background Transform("gui/textbox.png", xsize=1540, ysize=250, fit="fill")

style window:
    variant "small"
    background "gui/phone/textbox.png"
    xsize 1920
    ysize 360

# ------------------------------------------------------------
#   ЗАГОЛОВОК «ЗАГРУЗИТЬ» / «СОХРАНИТЬ»
# ------------------------------------------------------------

style load_title:
    size 50
    color "#e8dcc8c0"
    font "fonts/MakiSans.ttf"
    xalign 0.5
    text_align 0.5
    outlines [(2, "#3a2e1f", 0, 0)]

style load_page_label:
    size 28
    color "#d8ceb8b0"
    font "fonts/MakiSans.ttf"
    xalign 0.5
    text_align 0.5
    outlines [(1, "#3a2e1f", 0, 0)]

style load_page_label_text is load_page_label:
    size 28
    color "#d8ceb8b0"
    hover_color "#d8ceb8b0"
    font "fonts/MakiSans.ttf"
    xalign 0.5
    text_align 0.5

# ------------------------------------------------------------
#   ТРАНСФОРМЫ ДЛЯ СЛОТОВ СОХРАНЕНИЯ
# ------------------------------------------------------------

transform slot_zoom_in:
    anchor (0.5, 0.5)
    linear 0.15 zoom 1.06

transform slot_zoom_out:
    anchor (0.5, 0.5)
    linear 0.15 zoom 1.0

# ------------------------------------------------------------
#   КНОПКИ СТРАНИЦ
# ------------------------------------------------------------

style pnum_button is default:
    background None
    hover_background None
    selected_background None
    selected_hover_background None
    insensitive_background None
    focus_mask None
    padding (10, 5)
    xsize None
    ysize None

style pnum_button_text is default:
    size 26
    color "#d8ceb8b0"
    hover_color "#e8dcc8"
    selected_color "#e8dcc8"
    selected_hover_color "#ffffff"
    insensitive_color "#d8ceb880"
    font "fonts/MakiSans.ttf"
    xalign 0.5
    text_align 0.5
    outlines [(1, "#3a2e1f", 0, 0)]

style pnum_label is default:
    background None
    hover_background None
    selected_background None
    selected_hover_background None
    focus_mask None
    padding (10, 5)

style pnum_label_text is default:
    size 28
    color "#d8ceb8b0"
    hover_color "#e8dcc8"
    font "fonts/MakiSans.ttf"
    xalign 0.5
    text_align 0.5
    outlines [(1, "#3a2e1f", 0, 0)]

style pnum_slot_text is default:
    size 20
    color "#d8ceb8b0"
    font "fonts/MakiSans.ttf"
    xalign 0.5
    text_align 0.5