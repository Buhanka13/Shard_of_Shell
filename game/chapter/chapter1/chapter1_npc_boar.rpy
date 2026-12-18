# chapter1_npc_boar.rpy

# ============================================================
#   ГЛАВА 1: ДИАЛОГИ С КАБАНОМ
#   Исправлены анатомические неточности, ворчание в описаниях
#   Эмоции Миэль приведены к доступным (happy, thoughtful, sad, angry, scared)
# ============================================================

# ------------------------------------------------------------
#   ДИАЛОГИ С КАБАНОМ
# ------------------------------------------------------------
label boar_talk:
    # ------------------------------------------------------------
    #   ПЕРВОЕ ЗНАКОМСТВО
    # ------------------------------------------------------------
    if not boar_first_talk:
        show miel happy at left, listening
        show boar at right, listening
        "Кабан сидит у загона, задумчиво глядя в одну точку. Его клыки пожелтели от времени."
        "Он недовольно хрюкает, прежде чем ответить."
        show boar at right, speaking
        boar "Ты, кошка. Не видишь, я занят? Суп собрался варить."
        boar "Да вот главного ингредиента нет. Без сладкого корня суп — не суп, а вода."
        show boar at right, listening
        show miel happy at left, speaking
        miel_char "Сладкий корень? А где его найти?"
        show miel happy at left, listening
        show boar at right, speaking
        boar "В джунглях, под старым баньяном. Длинный, коричневый, пахнет мёдом."
        boar "Я старый, глаза плохо видят. Принесёшь? Дам орехов."
        show boar at right, listening
        show miel happy at left, speaking
        miel_char "Поищу! Мне нравится искать всякое."
        show miel happy at left, listening
        "Кабан снова недовольно хрюкает."
        boar "И не пытайся обмануть — я запахи различаю лучше любого пса."
        $ talked_to_boar = True
        $ boar_first_talk = True
        hide boar
        hide miel
        return
    else:
        show miel happy at left, listening
        show boar at right, speaking
        boar "Опять ты, кошка? Что на этот раз?"
        show boar at right, listening

    # ------------------------------------------------------------
    #   ГЛАВНОЕ МЕНЮ КАБАНА
    # ------------------------------------------------------------
    menu boar_menu:
        "Что ты хочешь спросить или сделать?"

        # ------------------------------------------------------------
        #   КВЕСТ: ПРИНЕСТИ СЛАДКИЙ КОРЕНЬ
        # ------------------------------------------------------------
        "Принёс сладкий корень" if q_root and not talked_to_boar_done:
            show miel happy at left, speaking
            miel_char "Вот! Я нашла сладкий корень. Тяжёлый, но пахнет вкусно."
            show miel happy at left, listening
            show boar at right, speaking
            boar "Да! Это он! Сладкий, сочный, самый лучший!"
            "Кабан жадно нюхает корень, его морда расплывается в довольной улыбке."
            boar "Ты, кошка, умеешь искать. Молодец. Держи орехи."
            "Он суёт морду в мешок и подаёт тебе горсть орехов на широкой лапе."
            boar "И запомни: если ещё что понадобится — приходи. Я хоть и ворчливый, но благодарность помню."
            show boar at right, listening
            show miel happy at left, speaking
            miel_char "Спасибо! Ты не такой уж и страшный."
            show miel happy at left, listening
            "Кабан недовольно ворчит."
            boar "Приходи, если что. Но не часто, а то я привыкну."
            $ talked_to_boar_done = True
            $ island_quests_done += 1
            $ inventory_items.append("орехи")
            hide boar
            hide miel
            return

        # ------------------------------------------------------------
        #   НАПОМИНАНИЕ О КОРНЕ
        # ------------------------------------------------------------
        "Нужна ещё помощь?" if not q_root and talked_to_boar:
            show miel happy at left, speaking
            miel_char "Я ещё не нашла корень. Где там его искать?"
            show miel happy at left, listening
            show boar at right, speaking
            boar "Ты что, оглохла? Я же сказал: в джунглях, под старым баньяном."
            boar "Не найдёшь корень — я стану ещё ворчливее. А это плохо для всех."
            show boar at right, listening
            show miel happy at left, speaking
            miel_char "Поняла, дядя кабан! Я постараюсь."
            show miel happy at left, listening
            "Кабан что-то неразборчиво ворчит и отворачивается."
            jump boar_menu

        # ------------------------------------------------------------
        #   ВОПРОС О ПРОШЛОМ
        # ------------------------------------------------------------
        "Почему ты всё время ворчишь?" if not talked_to_boar_past:
            show miel thoughtful at left, speaking
            miel_char "Дядя кабан, а почему ты всегда ворчишь? Ты ведь не злой."
            show miel thoughtful at left, listening
            show boar at right, speaking
            boar "Я не всегда был таким. Когда-то у меня была семья."
            "Он замолкает, и его голос становится тише."
            boar "Море забрало их. Шторм перевернул лодку. Я остался один."
            boar "С тех пор ворчу, чтобы не плакать. Ворчание — моя броня."
            show boar at right, listening
            show miel sad at left, speaking
            miel_char "Мне жаль... Но ты не один. У тебя есть мы, деревня."
            show miel sad at left, listening
            "Кабан издаёт тихое ворчание и отворачивается."
            boar "Иди, кошка. Не береди старое."
            $ talked_to_boar_past = True
            $ relation_boar += 5
            jump boar_menu

        # ------------------------------------------------------------
        #   ВОПРОС О ДРУЗЬЯХ
        # ------------------------------------------------------------
        "Расскажи о своих друзьях" if not talked_to_boar_friends:
            show miel thoughtful at left, speaking
            miel_char "Дядя кабан, а у тебя были друзья? Кроме нас?"
            show miel thoughtful at left, listening
            show boar at right, speaking
            boar "Были. Старый козёл с восточного склона, да пара чаек."
            boar "Давно это было. Теперь мало кто заходит."
            show boar at right, listening
            show miel sad at left, speaking
            miel_char "А я вот пришла. И мне с тобой интересно."
            show miel sad at left, listening
            "Кабан фыркает, но не злобно."
            boar "Ты добрая, кошка. Ладно, оставайся, если хочешь."
            $ talked_to_boar_friends = True
            $ relation_boar += 4
            jump boar_menu

        # ------------------------------------------------------------
        #   ЗАВЕРШЕНИЕ РАЗГОВОРА
        # ------------------------------------------------------------
        "Закончить разговор":
            show miel happy at left, speaking
            miel_char "Пойду я. Ты ворчи, но я всё равно приду."
            show miel happy at left, listening
            "Кабан недовольно ворчит."
            boar "И корень не забудь."
            show miel happy at left, speaking
            miel_char "Постараюсь. Пока, дядя кабан!"
            show miel happy at left, listening
            "Кабан что-то неразборчиво ворчит в ответ."
            hide boar
            hide miel
            return