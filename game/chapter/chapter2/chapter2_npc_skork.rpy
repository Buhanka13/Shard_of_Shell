# chapter2_npc_skork.rpy
# Линейные сцены Скорка. Диалоги вызываются из chapter2_main.rpy.

label skork_first_meeting:
    show skork at right, listening
    if skork_quest_done:
        "Старый ящер всматривается в тебя, потом узнаёт."
        show skork at right, speaking
        skork "Миэль?.. Это правда ты?"
        show skork at right, listening
        show miel sad at left, listening
        show miel sad at left, speaking
        miel_char "Скорк..."
        show miel sad at left, listening
        show skork at right, speaking
        skork "Я думал, тебя увели в другую сторону. Когда увидел чёрные паруса, я спрятался у лодок. Потом вернулся за дочерью. Не нашёл её."
        show skork at right, listening
        if relation_skork >= 30:
            show skork at right, speaking
            skork "Ты помогла мне на острове. Я помню. Думал, больше не увижу тебя."
            show skork at right, listening
        else:
            show skork at right, speaking
            skork "Мы не успели стать друзьями, но сейчас это не важно. Ты не одна."
            show skork at right, listening
    else:
        show skork at right, speaking
        skork "Очнулась, маленькая? Зови меня Скорк. Нас держат здесь давно."
        show skork at right, listening
        show miel scared at left, listening
        show miel scared at left, speaking
        miel_char "Я хочу домой."
        show miel scared at left, listening
        show skork at right, speaking
        skork "Я знаю. Я тоже. Только пока мы живы, надо держаться."
        show skork at right, listening
        "Он не обещает, что всё будет хорошо. Наверное, поэтому ты ему веришь."
    hide skork
    return


label skork_daughter:
    show miel thoughtful at left, listening
    show miel thoughtful at left, speaking
    miel_char "Ты говорил, что у тебя есть дочь. Она была на острове?"
    show miel thoughtful at left, listening
    show skork at right, listening
    show skork at right, speaking
    skork "Да. Маленькая, упрямая. Глаза зелёные, как море перед штормом. Когда начался пожар, она побежала к мангровым зарослям. Я бросился за ней, но пираты схватили меня."
    show skork at right, listening
    show miel thoughtful at left, speaking
    miel_char "Ты не знаешь, удалось ли ей спрятаться?"
    show miel thoughtful at left, listening
    show skork at right, speaking
    skork "Нет. И это хуже всего. Не знать — значит каждый день хоронить её и каждый день надеяться, что ошибся."
    show skork at right, listening
    "Ты думаешь о матери и отце. О том, что не знаешь, живы ли они."
    show miel thoughtful at left, speaking
    miel_char "Я тоже не знаю, где мои родители."
    show miel thoughtful at left, listening
    show skork at right, speaking
    skork "Тогда давай не будем говорить друг другу, что всё обязательно будет хорошо. Давай просто не перестанем надеяться."
    show skork at right, listening
    $ talked_to_skork_daughter = True
    $ relation_skork += 3
    $ hope += 1
    return


label skork_sea_maps:
    show skork at right, listening
    show miel thoughtful at left, listening
    show miel thoughtful at left, speaking
    miel_char "Ты ведь обещал научить меня читать карты."
    show miel thoughtful at left, listening
    show skork at right, speaking
    skork "Обещал. Течения, рифы, звёзды. Я хотел показать тебе, как по ним находят дорогу домой."
    show skork at right, listening
    show miel thoughtful at left, speaking
    miel_char "Теперь у меня нет карты."
    show miel thoughtful at left, listening
    show skork at right, speaking
    skork "Есть."
    show skork at right, listening
    "Он осторожно касается лапой твоей груди."
    show skork at right, speaking
    skork "Память. Она не покажет, где берег, но напомнит, ради чего ты должна до него добраться."
    show skork at right, listening
    "Ты прижимаешь осколок ракушки к груди."
    $ talked_to_skork_sea_maps = True
    $ relation_skork += 2
    return


label skork_escape:
    show skork at right, listening
    show miel thoughtful at left, listening
    show miel thoughtful at left, speaking
    miel_char "Шептунья говорит, что может устроить побег. Ты веришь ей?"
    show miel thoughtful at left, listening
    show skork at right, speaking
    skork "Я верю не словам. Я верю тому, как человек смотрит на дверь, когда думает, что никто не видит. Она давно ищет выход."
    show skork at right, listening
    show miel thoughtful at left, speaking
    miel_char "А ты?"
    show miel thoughtful at left, listening
    show skork at right, speaking
    skork "Я уже стар. Но я ещё могу поднять решётку, если она застрянет. Это тоже помощь."
    show skork at right, listening
    "Он пытается улыбнуться. На этот раз у него не получается."
    $ talked_to_skork_escape = True
    $ relation_skork += 2
    return


label skork_storm:
    show skork at right, listening
    show miel thoughtful at left, listening
    show miel thoughtful at left, speaking
    miel_char "Ты боишься шторма?"
    show miel thoughtful at left, listening
    show skork at right, speaking
    skork "Боюсь. Ящеры не созданы для открытого моря. Я не умею плавать."
    show skork at right, listening
    show miel thoughtful at left, speaking
    miel_char "Тогда мы найдём лодку. Я помогу тебе."
    show miel thoughtful at left, listening
    show skork at right, speaking
    skork "Послушай меня, Миэль. Если придётся выбирать между тем, чтобы вернуться за мной, и тем, чтобы жить, — выбирай жизнь."
    show skork at right, listening
    show miel thoughtful at left, speaking
    miel_char "Не проси меня об этом."
    show miel thoughtful at left, listening
    show skork at right, speaking
    skork "Я не прошу. Я хочу, чтобы ты помнила: ты не виновата, если не можешь спасти всех."
    show skork at right, listening
    $ talked_to_skork_storm = True
    return
