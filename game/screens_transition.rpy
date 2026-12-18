# screens_transition.rpy
# ------------------------------------------------------------
#   ЭКРАН КАТ-СЦЕНЫ ПЕРЕХОДА МЕЖДУ ГЛАВАМИ
# ------------------------------------------------------------

screen chapter_transition_card(message):
    # Модальный экран закрывает доступ к кнопкам и другим экранам под ним.
    modal True
    zorder 200

    # Чёрный фон на весь экран.
    add Solid("#000000")

    # Текст расположен точно по центру экрана.
    text message:
        xalign 0.5
        yalign 0.5
        xmaximum 1600
        text_align 0.5
        font "fonts/MakiSans.ttf"
        size 48
        color "#FFFFFF"
        outlines [(2, "#000000", 0, 0)]

    # Обычное нажатие/касание переводит к следующей надписи.
    key "dismiss" action Return()

    # Горячая клавиша пропуска остаётся доступной даже при скрытом quick_menu.
    # Skip() включает пропуск, но не меняет глобальные настройки Ren'Py.
    key "skip" action Skip()

    # Не открываем игровое меню клавишей Escape во время кат-сцены.
    key "game_menu" action NullAction()
