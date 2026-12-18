# chapter1_npc_skork.rpy

# ============================================================
#   ГЛАВА 1: ДИАЛОГИ СО СКОРКОМ
#   Исправлены мелкие шероховатости
#   Эмоции Миэль приведены к доступным (happy, thoughtful, sad, angry, scared)
# ============================================================

# ------------------------------------------------------------
#   ДИАЛОГИ СО СКОРКОМ
# ------------------------------------------------------------
label skork_talk:
    # ------------------------------------------------------------
    #   ПЕРВОЕ ЗНАКОМСТВО
    # ------------------------------------------------------------
    if not skork_first_talk:
        show miel happy at left, listening
        show skork at right, listening
        "Скорк сидит на земле, скрестив ноги, и возится с лодкой. Чешуя блестит на солнце."
        "Его длинный хвост лениво шевелится, а когти постукивают по дереву."
        show skork at right, speaking
        skork "А, это ты, кошка. Я слышал о тебе."
        skork "Дочь Са'Марра. Он хороший отец, и ты, видно, пошла в него."
        skork "Я чинил лодку, да вот беда — нет ни смолы, ни досок."
        skork "Без лодки я как рыба без воды."
        show skork at right, listening
        show miel happy at left, speaking
        miel_char "Я могу помочь! Что нужно принести?"
        show miel happy at left, listening
        show skork at right, speaking
        skork "Смолу из джунглей и доски с корабельного кладбища."
        skork "Я научу тебя читать морские карты. И расскажу о землях, которые видел."
        show skork at right, listening
        show miel happy at left, speaking
        miel_char "Я справлюсь! Жди."
        show miel happy at left, listening
        $ talked_to_skork = True
        $ q_skork_boat = True
        $ skork_first_talk = True
        hide skork
        hide miel
        return
    else:
        show miel happy at left, listening
        show skork at right, speaking
        skork "Вернулась? Что-то принесла или просто поболтать?"
        show skork at right, listening

    # ------------------------------------------------------------
    #   ГЛАВНОЕ МЕНЮ СКОРКА
    # ------------------------------------------------------------
    menu skork_menu:
        "Что ты хочешь спросить или сделать?"

        # ------------------------------------------------------------
        #   КВЕСТ: ПРИНЕСТИ МАТЕРИАЛЫ
        # ------------------------------------------------------------
        "Я принесла материалы" if q_skork_boat and talked_to_skork_done and not talked_to_skork_reward:
            show miel happy at left, speaking
            miel_char "Вот доски и смола. Тяжёлые, но я справилась."
            show miel happy at left, listening
            show skork at right, speaking
            skork "Отлично! Прямо то, что нужно. Спасибо, маленькая."
            "Он откладывает работу и садится рядом с тобой. Скорк рассеянно царапает когтями доску."
            skork "Я обещал награду. В пещере есть рисунки — символ затонувшего корабля."
            skork "Говорят, там клад. Но море забирает тех, кто не знает, как просить."
            skork "Я научу тебя читать карты. Это твоя награда."
            show skork at right, listening
            show miel happy at left, speaking
            miel_char "Клад? Настоящий? Вот это да!"
            show miel happy at left, listening
            $ talked_to_skork_reward = True
            $ island_quests_done += 1
            $ skork_quest_done = True
            $ inventory_items.append("карта сокровищ (часть)")
            "Скорк протягивает тебе обрывок старой карты. Бумага тёплая и пахнет солью."
            show skork at right, speaking
            skork "Приходи, когда захочешь изучить карту подробнее. А пока — удачи, кошка."
            show skork at right, listening
            show miel happy at left, speaking
            miel_char "Спасибо, Скорк! Я запомню."
            show miel happy at left, listening
            hide skork
            hide miel
            return

        # ------------------------------------------------------------
        #   НАПОМИНАНИЕ О МАТЕРИАЛАХ
        # ------------------------------------------------------------
        "Напомни, что нужно найти" if q_skork_boat and not talked_to_skork_done:
            show miel happy at left, speaking
            miel_char "Я ещё ищу смолу и доски. Где их найти?"
            show miel happy at left, listening
            show skork at right, speaking
            skork "Смолу — у старого баньяна. Доски — на корабельном кладбище."
            skork "Выбирай крепкие, без червоточин."
            show skork at right, listening
            show miel happy at left, speaking
            miel_char "Поняла! Скоро принесу."
            show miel happy at left, listening
            jump skork_menu

        # ------------------------------------------------------------
        #   РАССКАЗ О ПУТЕШЕСТВИЯХ
        # ------------------------------------------------------------
        "Расскажи о своих путешествиях" if not talked_to_skork_travels:
            show miel thoughtful at left, speaking
            miel_char "Скорк, а где ты был? Что видел?"
            show miel thoughtful at left, listening
            show skork at right, speaking
            skork "Я видел остров, где деревья растут вверх ногами."
            skork "Землю, где никогда не кончается зима, и люди ходят в шкурах."
            skork "Есть место, где люди не говорят — они поют."
            skork "Но наш остров — лучший. Здесь пахнет свободой и мёдом."
            show skork at right, listening
            show miel happy at left, speaking
            miel_char "Как интересно! А я увижу эти земли когда-нибудь?"
            show miel happy at left, listening
            skork "Может быть. Если у тебя будет лодка и смелое сердце."
            show miel happy at left, speaking
            miel_char "Обещаю, что когда-нибудь у меня будет лодка. И я поплыву!"
            show miel happy at left, listening
            skork "Тогда не забудь взять карту. И слушай море."
            $ talked_to_skork_travels = True
            $ relation_skork += 5
            jump skork_menu

        # ------------------------------------------------------------
        #   РАССКАЗ О КАРТАХ
        # ------------------------------------------------------------
        "Расскажи о картах" if talked_to_skork_reward and not talked_to_skork_maps:
            show miel happy at left, speaking
            miel_char "Скорк, а как читать карты? Там много знаков."
            show miel happy at left, listening
            show skork at right, speaking
            skork "Карта — это не просто линии. Это память тех, кто прошёл до тебя."
            skork "Каждый символ — предупреждение или подсказка. Научишься видеть их — море станет другом."
            show miel thoughtful at left, speaking
            miel_char "А если я ошибусь?"
            show miel thoughtful at left, listening
            skork "Ошибка — тоже урок. Главное — не бояться."
            $ talked_to_skork_maps = True
            $ relation_skork += 4
            jump skork_menu

        # ------------------------------------------------------------
        #   ПОЧЕМУ СКОРК ОДИН
        # ------------------------------------------------------------
        "Почему ты один?" if not talked_to_skork_alone:
            show miel sad at left, speaking
            miel_char "Скорк, а почему ты живёшь один? Тебе не грустно?"
            show miel sad at left, listening
            show skork at right, speaking
            skork "Я не один. У меня есть лодка, море и воспоминания."
            "Он смотрит на горизонт, и его хвост замирает."
            skork "Иногда одиночество — это свобода. Но ты напомнила, что есть и другое."
            show miel happy at left, speaking
            miel_char "Теперь у тебя есть я. Буду заходить."
            show miel happy at left, listening
            skork "Приходи. Я расскажу тебе о звёздах."
            $ talked_to_skork_alone = True
            $ relation_skork += 5
            jump skork_menu

        # ------------------------------------------------------------
        #   ЗАВЕРШЕНИЕ РАЗГОВОРА
        # ------------------------------------------------------------
        "Закончить разговор":
            show miel happy at left, speaking
            miel_char "Я пойду. Постараюсь найти материалы."
            show miel happy at left, listening
            skork "Иди, кошка. Я буду здесь."
            show miel happy at left, speaking
            miel_char "Я скоро вернусь, Скорк!"
            show miel happy at left, listening
            skork "Буду ждать, маленькая."
            hide skork
            hide miel
            return