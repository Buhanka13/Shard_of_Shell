# chapter2_npc_shep.rpy
# История и характер Шептуньи. Вторая глава остаётся линейной.

label shep_past:
    show shep at right, listening
    show miel thoughtful at left, listening
    show miel thoughtful at left, speaking
    miel_char "Ты давно здесь?"
    show miel thoughtful at left, listening
    show shep at right, speaking
    shep "Достаточно, чтобы перестать считать дни. До этого я жила в городе, где дома были выше скал. Частенько сидела за изучением заклинаний. У меня был брат."
    show shep at right, listening
    show miel thoughtful at left, speaking
    miel_char "Он тоже был магом?"
    show miel thoughtful at left, listening
    show shep at right, speaking
    shep "Нет. Он был моряком. Он умел возвращаться домой даже в туман. Когда пираты пришли, он спрятал меня, а сам отвлёк их. Больше я его не видела."
    show shep at right, listening
    "Она говорит ровно, почти без выражения. Только пальцы сжимаются так сильно, что белеют костяшки."
    show shep at right, speaking
    shep "Я не знаю, погиб ли он. Иногда это незнание держит крепче цепей."
    show shep at right, listening
    $ talked_to_shep_past = True
    $ hope += 1
    return


label shep_miel:
    show shep at right, listening
    show miel sad at left, listening
    show miel sad at left, speaking
    miel_char "Мой остров пах мёдом. У нас были дом, море, деревья. Мама пела, когда готовила. Отец чинил сети."
    show miel sad at left, listening
    show shep at right, speaking
    shep "Ты говоришь о них так, будто всё ещё можешь услышать."
    show shep at right, listening
    show miel sad at left, speaking
    miel_char "Я боюсь забыть их голоса."
    show miel sad at left, listening
    show shep at right, speaking
    shep "Тогда рассказывай о них. Не только о том, как их потеряла. Рассказывай, какими они были, когда были счастливы."
    show shep at right, listening
    "Ты рассказываешь про ракушку матери, про отцовские руки и про смех родителей. Слова выходят медленно, будто ты вытаскиваешь их из воды."
    show shep at right, speaking
    shep "Вот. Теперь я тоже немного их знаю."
    show shep at right, listening
    $ talked_to_shep_miel = True
    $ shep_trust = True
    $ hope += 1
    return


label shep_magic:
    show shep at right, listening
    show miel thoughtful at left, listening
    show miel thoughtful at left, speaking
    miel_char "Твоя магия правда может нас спасти?"
    show miel thoughtful at left, listening
    show shep at right, speaking
    shep "Раньше я могла создавать целые иллюзии. Сейчас получается только силуэт и голос. На несколько мгновений."
    show shep at right, listening
    show miel thoughtful at left, speaking
    miel_char "А если не получится?"
    show miel thoughtful at left, listening
    show shep at right, speaking
    shep "Тогда мы проиграем. Я не стану обещать тебе чудо. Но у нас есть план, и я не собираюсь сдаваться."
    show shep at right, listening
    "Впервые за долгое время кто-то говорит с тобой не как с ребёнком, которого нужно успокоить, а как с человеком, которому доверяют дело."
    $ talked_to_shep_magic = True
    return


label shep_future:
    show shep at right, listening
    show miel thoughtful at left, listening
    show miel thoughtful at left, speaking
    miel_char "Что ты сделаешь, если мы выберемся?"
    show miel thoughtful at left, listening
    show shep at right, speaking
    shep "Сначала найду берег, где можно спать и не вздрагивать от каждого шага. Потом попробую узнать, что стало с братом."
    show shep at right, listening
    show miel thoughtful at left, speaking
    miel_char "А если его уже нет?"
    show miel thoughtful at left, listening
    show shep at right, speaking
    shep "Тогда я всё равно буду жить. Не потому, что забыла его. Потому, что он хотел бы, чтобы я жила."
    show shep at right, listening
    "Ты думаешь об отце. О его последнем приказе."
    show shep at right, speaking
    shep "А ты?"
    show shep at right, listening
    show miel thoughtful at left, speaking
    miel_char "Я хочу найти родителей. Даже если для этого придётся пройти весь мир."
    show miel thoughtful at left, listening
    show shep at right, speaking
    shep "Тогда будем идти. По одному дню за раз."
    show shep at right, listening
    $ talked_to_shep_future = True
    return
