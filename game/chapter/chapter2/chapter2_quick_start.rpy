# chapter2_quick_start.rpy
# Быстрый старт из меню выбора главы. Это не режим исследования:
# вопросы лишь восстанавливают два факта из первой главы.

label chapter2_quick_start:
    scene black with fade
    "Перед началом второй главы вспомним, что произошло на острове."

    menu:
        "Как Миэль встретила нападение пиратов?"
        "Послушалась мать и спряталась в пещере":
            $ choice_path = "cave"
        "Побежала к отцу на берег":
            $ choice_path = "father"

    menu:
        "Успела ли Миэль помочь Скорку с лодкой?"
        "Да. Они успели подружиться":
            $ skork_quest_done = True
            $ q_skork_boat = True
            $ talked_to_skork = True
            $ talked_to_skork_done = True
            $ talked_to_skork_reward = True
            $ relation_skork = 50
        "Нет. Они почти не успели познакомиться":
            $ skork_quest_done = False
            $ relation_skork = 20

    call chapter2_reset_run
    jump chapter2_start
