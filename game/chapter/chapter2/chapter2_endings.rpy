# chapter2_endings.rpy
# Поражение и общая кат-сцена завершения второй главы.

label failure_by_storm:
    scene bg_hold with fade
    "Ты хватаешься за ключи, но пальцы не слушаются. Боль вспыхивает в ладони, в глазах темнеет, и связка падает в воду под решёткой."
    "Шептунья пытается отвлечь охранника ещё раз, но иллюзия распадается."
    $ chapter2_failure_reason = "Побег сорвался во время шторма."
    jump bad_end_common


label failure_by_guard:
    scene bg_hold with fade
    "Охранник замечает тебя. Шептунья бросается между вами, но её магия гаснет."
    "Тебя хватают за плечо и оттаскивают от ключей. Скорк кричит твоё имя."
    $ chapter2_failure_reason = "Охрана заметила попытку побега."
    jump bad_end_common


label failure_return_for_skork:
    scene bg_storm with fade
    "Ты бросаешься обратно к Скорку. Волна накрывает палубу и сбивает тебя с ног."
    "Шептунья пытается удержать твою руку, но пальцы соскальзывают."
    "Когда ты приходишь в себя, руки снова связаны. Скорка рядом нет."
    $ chapter2_failure_reason = "Ты не смогла добраться до Скорка и была схвачена охраной."
    jump bad_end_common


label failure_stay_in_hold:
    scene bg_hold with fade
    "Ты не можешь заставить себя двинуться. Шептунья зовёт тебя, Скорк держит решётку, но страх сковывает ноги."
    "Охранник находит вас прежде, чем ты успеваешь решиться."
    $ chapter2_failure_reason = "Ты не смогла продолжить побег."
    jump bad_end_common


label bad_end_common:
    scene black with fade
    "Ты не погибла."
    "Корабль пережил шторм и дошёл до порта. Тебя снова заперли, а наутро увели вместе с другими пленниками."
    "Шептунью ты больше не увидела. Скорка тоже. Ты не знаешь, выбрался ли кто-нибудь из тех клеток."
    "Последнее, что ты слышишь, — чужой голос, называющий цену за твою жизнь."
    if chapter2_failure_reason:
        "Ты помнишь только одно: [chapter2_failure_reason]"
    "Ты закрываешь ладонь вокруг осколка ракушки. Даже теперь они не смогли забрать твоё имя."
    $ shep_alive = None
    $ shep_saved = False
    call chapter2_ending_cards("Побег не удался.", "Глава 2 завершена.")

    $ _chapter2_old_quick_menu = quick_menu
    $ quick_menu = False
    window hide
    call screen chapter2_defeat_screen
    $ quick_menu = _chapter2_old_quick_menu

    if _return == "chapters":
        jump chapter_select
    else:
        $ renpy.quit()
    return


# Чёрные карточки используются для обеих концовок главы — как в финале первой главы.
label chapter2_ending_cards(first_card, second_card=None, third_card=None):
    $ renpy.stop_skipping()
    $ _chapter2_previous_quick_menu = quick_menu
    $ quick_menu = False
    window hide
    scene black with fade
    $ renpy.pause(0.3, hard=True)

    call screen chapter_transition_card(first_card)
    if second_card:
        call screen chapter_transition_card(second_card)
    if third_card:
        call screen chapter_transition_card(third_card)

    scene black with fade
    $ renpy.pause(0.3, hard=True)
    $ quick_menu = _chapter2_previous_quick_menu
    return


screen chapter2_defeat_screen():
    modal True
    zorder 250
    add Solid("#000000")

    vbox:
        xalign 0.5
        yalign 0.5
        spacing 28

        text "ПОБЕГ НЕ УДАЛСЯ" size 48 color "#FFFFFF" xalign 0.5 text_align 0.5
        text "Глава 2 завершена." size 26 color "#BBBBBB" xalign 0.5 text_align 0.5

        null height 12

        textbutton "Выбрать главу":
            xalign 0.5
            action Return("chapters")

        textbutton "Выйти из игры":
            xalign 0.5
            action Quit(confirm=False)
