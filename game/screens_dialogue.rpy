# screens_dialogue.rpy

# ------------------------------------------------------------
#   ЭКРАНЫ ДИАЛОГА, ВВОДА И ВЫБОРА
# ------------------------------------------------------------

screen say(who, what):
    window:
        id "window"
        if who is not None:
            window:
                id "namebox"
                style "namebox"
                text who id "who"
        text what id "what"
    if not renpy.variant("small"):
        add SideImage() xalign 0.0 yalign 1.0

init python:
    config.character_id_prefixes.append('namebox')

style say_label is default
style say_dialogue is default
style say_thought is say_dialogue
style namebox is default
style namebox_label is say_label

style namebox:
    xpos 70
    ypos 30
    xsize None
    xminimum 400
    xmaximum 620
    ysize 60
    background Frame("gui/namebox.png", gui.namebox_borders, tile=gui.namebox_tile, xalign=0.0)
    padding gui.namebox_borders.padding

style say_label:
    font "fonts/MakiSans.ttf"
    properties gui.text_properties("name", accent=True)
    layout "nobreak"
    xalign 0.0
    yalign 0.5

style say_dialogue:
    font "fonts/MakiSans.ttf"
    size 36
    properties gui.text_properties("dialogue")
    xpos 60
    ypos 80
    xsize 1400
    adjust_spacing False

screen input(prompt):
    style_prefix "input"
    window:
        vbox:
            xpos 30
            ypos 75
            xsize 1140
            text prompt style "input_prompt"
            input id "input"

style input_prompt is default
style input_prompt:
    xalign 0.0
    properties gui.text_properties("input_prompt")

style input:
    xalign 0.0
    xmaximum 1140

screen choice(items):
    style_prefix "choice"
    vbox:
        for i in items:
            textbutton i.caption action i.action

style choice_vbox is vbox
style choice_button is button
style choice_button_text is button_text

style choice_vbox:
    xalign 0.5
    ypos 405
    yanchor 0.5
    spacing gui.choice_spacing

style choice_button is default:
    properties gui.button_properties("choice_button")

style choice_button_text is default:
    properties gui.text_properties("choice_button")