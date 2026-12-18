# chapter2_npc_pirates.rpy
# Важные сцены с пиратами. Никакого свободного перемещения по кораблю.

label captain_inspection:
    show miel scared at center, listening
    "На палубе сидит толстый мужчина с бородой, заплетённой в две косички. На шее золотая цепь."
    show master_char at right, listening
    show master_char at right, speaking
    master_char "Так это та мелкая, что укусила моего человека."
    show master_char at right, listening
    "Он смотрит на тебя так, будто оценивает не живое существо, а вещь на рынке."
    show master_char at right, speaking
    master_char "Крепкая. Зубы хорошие. На арене такая продержится дольше остальных."
    show master_char at right, listening
    menu:
        "Как ты ответишь?"
        "Сказать, что ты не вещь":
            show miel angry at center, listening
            show miel angry at center, speaking
            miel_char "Я не ваша вещь. У меня есть имя."
            show miel angry at center, listening
            show master_char at right, speaking
            master_char "У всех товаров есть имена, пока их не продали."
            show master_char at right, listening
            "Крюкастый ударяет тебя по лицу. Во рту появляется вкус крови."
            $ master_reaction = "огрызнулась"
            $ miel_health -= 1
            $ hope += 1
        "Молчать и смотреть на него":
            show miel scared at center, listening
            "Ты опускаешь глаза, но заставляешь себя запомнить всё: лицо капитана, лестницу и то, как охранник держит связку ключей."
            show master_char at right, speaking
            master_char "Вот так лучше."
            show master_char at right, listening
            $ master_reaction = "молчала"
        "Заплакать и попросить отпустить":
            show miel sad at center, listening
            show miel sad at center, speaking
            miel_char "Пожалуйста... Я хочу домой."
            show miel sad at center, listening
            show master_char at right, speaking
            master_char "Все хотят домой. Не всем повезло иметь дом."
            show master_char at right, listening
            "Он машет рукой. Тебя уводят, будто разговор был о погоде."
            $ master_reaction = "заплакала"
            $ hope -= 1
    hide master_char
    if miel_health <= 0:
        $ chapter2_failure_reason = "После осмотра у тебя почти не осталось сил."
        jump failure_by_guard
    "Когда тебя возвращают в трюм, Скорк долго молчит."
    if master_reaction == "огрызнулась":
        show skork at right, speaking
        skork "Твоя злость не делает тебя плохой. Только береги силы."
        show skork at right, listening
    elif master_reaction == "молчала":
        show skork at right, speaking
        skork "Ты запомнила, как он держит связку. Хорошо. Иногда выжить — уже сопротивление."
        show skork at right, listening
    else:
        show skork at right, speaking
        skork "Слёзы не позор. Они напоминают, что ты ещё чувствуешь."
        show skork at right, listening
    return


label guard_check:
    show miel thoughtful at left, listening
    "На следующий день охранник снова спускается в трюм с фонарём. Связка ключей звякает у него на поясе."
    show wooden_leg at center, listening
    show wooden_leg at center, speaking
    wooden_leg "До порта осталось недолго. Не заставляйте меня работать лишний раз."
    show wooden_leg at center, listening
    if not keys_caught:
        menu:
            "Куда направить взгляд?"
            "Запомнить связку ключей":
                "Ты следишь за его руками и замечаешь ключ с короткой зубчатой бородкой."
                $ keys_caught = True
                $ hope += 1
            "Не смотреть на охранника":
                "Ты опускаешь голову. Сейчас важнее не привлечь внимание."
    else:
        "Ты уже знаешь, за какой связкой следить. Запоминаешь, как охранник открывает замки."
    hide wooden_leg
    return


label hear_storm_talk:
    scene bg_hold with fade
    show miel scared at center, listening
    show hook at left, listening
    show wooden_leg at right, listening
    "Ночью над головой слышны голоса. Ты не спишь и различаешь каждое слово."
    show hook at left, speaking
    hook "Капитан велел идти к порту до конца шторма."
    show hook at left, listening
    show wooden_leg at right, speaking
    wooden_leg "А пленники?"
    show wooden_leg at right, listening
    show hook at left, speaking
    hook "Девчонку — на арену. Тифлинга — покупателю с юга. Старого ящера отправят на доки."
    show hook at left, listening
    show wooden_leg at right, speaking
    wooden_leg "А остальные?"
    show wooden_leg at right, listening
    show hook at left, speaking
    hook "Если переживут шторм — продадим. Если нет, море сэкономит нам работу."
    show hook at left, listening
    "Шаги удаляются. Ты смотришь на Шептунью. Она тоже всё слышала."
    hide hook
    hide wooden_leg
    show shep at right, speaking
    shep "Теперь времени меньше, чем мы думали."
    show shep at right, listening
    $ heard_storm_talk = True
    return
