# chapter2_minor_npcs.rpy
# Небольшие линейные эпизоды с пленниками.

label otter_meet:
    scene bg_hold with dissolve
    "В дальней клетке сидит старая выдра. Ты замечала её раньше, но она почти не двигалась."
    show otter at right, listening
    show otter at right, speaking
    otter "Подойди поближе, девочка. Я не стану тебя трогать."
    show otter at right, listening
    show miel thoughtful at left, listening
    show miel thoughtful at left, speaking
    miel_char "Как вас зовут?"
    show miel thoughtful at left, listening
    show otter at right, speaking
    otter "Тётя Ри. Когда-то у меня был дом у реки. Теперь я помню только звук дождя по крыше."
    show otter at right, listening
    show miel thoughtful at left, speaking
    miel_char "Вы давно здесь?"
    show miel thoughtful at left, listening
    show otter at right, speaking
    otter "Достаточно, чтобы перестать считать. Но я всё ещё помню своё имя. И твоё запомню, если скажешь."
    show otter at right, listening
    show miel thoughtful at left, speaking
    miel_char "Миэль."
    show miel thoughtful at left, listening
    show otter at right, speaking
    otter "Красивое имя. Не отдавай его им."
    show otter at right, listening
    "Она протягивает лапу. В ней зажат крошечный узелок из ткани."
    show otter at right, speaking
    otter "Это не ключ и не волшебство. Просто кусочек ткани. Когда будешь бояться, держи его. Иногда человеку нужно что-то маленькое, что принадлежит только ему."
    show otter at right, listening
    "Ты берёшь узелок. Он пахнет речной водой и старым деревом. Почти как дом."
    $ met_otter = True
    $ hope += 1
    return


label fight_scene:
    scene bg_hold with dissolve
    show miel scared at chapter2_cell_miel_position, listening
    show skork at right, listening

    "На двенадцатый день шум будит весь трюм. Он доносится из общей клетки в дальнем конце прохода — туда поместили сразу нескольких взрослых пленников."
    "Твоя клетка заперта отдельно. Между вами — широкий проход и ещё одна решётка."
    "Двое пленников спорят из-за маленького куска хлеба."
    "Один уверяет, что спрятал его для больного соседа. Другой, осунувшийся и злой от голода, требует отдать хлеб сейчас."
    "Сначала они только толкаются. Потом один хватает другого за одежду и прижимает к прутьям общей клетки. Тот падает на бок и закрывает голову руками."
    "Никто не может добраться до них: остальные пленники отступают к стенам, а двери клеток заперты. Кто-то просит их остановиться, но его голос тонет в ругани."

    "Ты хватаешься за прутья своей клетки."
    show miel scared at chapter2_cell_miel_position, speaking
    miel_char "Хватит! Пожалуйста! Он уже не дерётся!"
    show miel scared at chapter2_cell_miel_position, listening

    "На секунду кажется, что тебя никто не услышал. Но из общей клетки доносится ещё один голос:"
    "Хватит..."
    "Потом второй. Третий. Даже те, кто до этого молчал, начинают просить остановиться."
    "Сильный пленник замирает. Он смотрит на упавшего, потом на остальных. Несколько секунд тяжело дышит, затем отпускает одежду и отступает."
    "Упавший пленник медленно отползает к стене общей клетки. Ты хочешь подойти к нему, но перед тобой всё та же запертая решётка. Ты даже не можешь спросить, сильно ли он ушибся."
    "По проходу раздаются шаги. Охранник ударяет дубинкой по прутьям общей клетки."
    hook "Ещё один такой шум — и завтра никто из вас не получит ни крошки. Поняли?"
    "Пленники молчат. Охранник уходит, а в трюме ещё долго слышно только тяжёлое дыхание."

    show skork at right, speaking
    skork "Ты не могла до них добраться, Миэль. Даже если бы захотела."
    show skork at right, listening
    show miel scared at chapter2_cell_miel_position, speaking
    miel_char "Я знаю. Но я не могла просто смотреть."
    show miel scared at chapter2_cell_miel_position, listening
    show skork at right, speaking
    skork "Понимаю. Только не вини себя за то, чего не можешь изменить. Здесь у каждого своя решётка. Иногда это самое страшное."
    show skork at right, listening

    $ fought_prisoners = True
    $ hope += 1
    return
