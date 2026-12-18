# chapter1_npc_father.rpy

# ============================================================
#   ГЛАВА 1: ДИАЛОГИ С ОТЦОМ (Са'Марр)
#   Полная версия с завершающими репликами и темпом
#   Эмоции Миэль приведены к доступным (happy, thoughtful, sad, angry, scared)
# ============================================================

# ------------------------------------------------------------
#   ДИАЛОГИ С ОТЦОМ
# ------------------------------------------------------------
label father_talk:
    if not father_first_talk:
        show miel happy at left, listening
        show father smile at right, listening
        "Ты подходишь ближе. Шум прибоя здесь глуше, а запах смолы и соли становится сильнее."
        "Отец поднимает голову. В его золотых глазах пляшут солнечные зайчики."
        show father smile at right, speaking
        father "Моя звёздочка! Устала бегать по острову?"
        show father smile at right, listening
        show miel happy at left, speaking
        miel_char "Немножко. Но это приятная усталость, пап."
        show miel happy at left, listening
        "Он хлопает ладонью по песку рядом с собой, и ты садишься, ощущая тепло его плеча."
        "Некоторое время вы молчите. Только волны накатывают и отступают, словно дышат."
        show father smile at right, speaking
        father "Ты сегодня много бегала по острову."
        if has_visited_mangroves and has_visited_cliffs:
            father "Я видел, как ты мчалась к манграм, а потом на скалы."
        elif has_visited_mangroves:
            father "Я видел, как ты копалась в мангровых корнях — настоящая искательница."
        elif has_visited_cliffs:
            father "Я видел, как ты карабкалась на скалы. Дух захватывает, правда?"
        else:
            father "Ты везде успеваешь — как ветер."
        show father smile at right, listening
        show miel happy at left, speaking
        miel_char "Мне так интересно всё! Я хочу узнать каждый уголок нашего острова."
        show miel happy at left, listening
        show father smile at right, speaking
        father "Точь-в-точь как твоя мать в детстве — непоседа."
        "Он усмехается, проводя пальцами по верёвке."
        father "Знаешь, она могла исчезнуть на целый день. Я волновался, а она смеялась."
        father "Говорила, что море ей не враг."
        show father smile at right, listening
        show miel happy at left, speaking
        miel_char "Мама и сейчас смелая. Наверное, я в неё."
        show miel happy at left, listening
        "Ты чувствуешь, как его голос мягко обволакивает, точно тёплая вода."
        show father smile at right, speaking
        father "Будь осторожна, звёздочка. Наш остров полон тайн."
        father "Дальняя пещера вся в странных знаках, а под старым баньяном, говорят, живут духи."
        father "Я не знаю, правда ли это. Но лучше не рисковать одной."
        show father smile at right, listening
        show miel thoughtful at left, speaking
        miel_char "Я буду осторожна, обещаю. Но ведь тайны для того и существуют, чтобы их разгадывать?"
        show miel thoughtful at left, listening
        "Отец качает головой, но в глазах — гордость."
        show father smile at right, speaking
        father "Вся в меня. Ладно, что ты хочешь обсудить?"
        show father smile at right, listening
        $ father_first_talk = True
    else:
        show miel happy at left, listening
        show father smile at right, speaking
        father "Снова пришла, звёздочка? Я рад. Что у тебя на уме?"
        show father smile at right, listening
        show miel happy at left, speaking
        miel_char "Да так, просто хотела побыть с тобой. Или спросить кое-что."
        show miel happy at left, listening

    menu father_menu:
        "Что ты хочешь спросить или сделать?"

        # ------------------------------------------------------------
        #   ВОПРОС: СОВЕТ СТАРЕЙШИН
        # ------------------------------------------------------------
        "Спросить о совете старейшин" if not talked_to_father_council:
            show miel thoughtful at left, speaking
            miel_char "Пап, ты говорил о совете. Что там будет происходить?"
            show miel thoughtful at left, listening
            show father smile at right, speaking
            father "Старейшины встревожены. Кве говорит, что чувствует перемены."
            father "Кабан молчит, но я вижу — он знает больше, чем показывает."
            "Отец кладёт руку тебе на плечо. Ладонь тяжёлая и надёжная."
            father "Я хочу, чтобы ты была там, Миэль. Слушай и запоминай."
            father "Иногда молчание — лучший способ понять правду."
            show father smile at right, listening
            show miel thoughtful at left, speaking
            miel_char "А если я чего-то не пойму? Можно будет потом спросить тебя?"
            show miel thoughtful at left, listening
            show father smile at right, speaking
            father "Конечно. Я всегда здесь. Что бы ни случилось, помни: у тебя есть дом. Есть мы."
            "Его голос чуть дрогнул. Тебе показалось, или он хотел сказать что-то ещё?"
            show father smile at right, listening
            $ relation_father += 2
            $ talked_to_father_council = True
            jump father_menu

        # ------------------------------------------------------------
        #   ПОМОЩЬ С СЕТЬЮ
        # ------------------------------------------------------------
        "Помочь с сетью" if not talked_to_father_help:
            show miel happy at left, speaking
            miel_char "Давай я помогу тебе с этой противной сетью! Ты, наверное, устал."
            show miel happy at left, listening
            show father smile at right, speaking
            father "Ох, спасибо, звёздочка. Эта сеть меня доконает!"
            father "Вчера здоровенная рыбина все узлы перепутала."
            "Он сердито дёргает верёвку, но в уголках глаз прячется смех."
            "Ты берёшь край сети. Верёвка пахнет солью."
            father "Нет-нет, ослабь этот узел, а теперь потяни за кончик."
            father "Узлы не любят силу. Они любят терпение."
            show father smile at right, listening
            show miel happy at left, speaking
            miel_char "Получается! Смотри, этот узел почти развязался."
            show miel happy at left, listening
            show father smile at right, speaking
            father "Умница! Быстро учишься."
            father "Когда-нибудь ты станешь лучшей рыболовкой на острове."
            show father smile at right, listening
            show miel happy at left, speaking
            miel_char "Правда? А ты меня научишь ловить большую рыбу?"
            show miel happy at left, listening
            show father smile at right, speaking
            father "Обязательно. Но сначала нужно справиться с сетями."
            "Ты чувствуешь, как его похвала согревает изнутри, точно глоток горячего отвара."
            show father smile at right, listening

            # ------------------------------------------------------------
            #   РЕАКЦИЯ НА ПОМОЩЬ
            # ------------------------------------------------------------
            menu:
                "Тебе понравилось возиться с узлами?"

                "Да, это как головоломка!":
                    show miel happy at left, speaking
                    miel_char "Очень! Интересно распутывать и смотреть, как всё становится ровным."
                    show miel happy at left, listening
                    show father smile at right, speaking
                    father "Значит, у тебя талант к терпеливой работе."
                    show father smile at right, listening
                    show miel happy at left, speaking
                    miel_char "Научишь меня ещё чему-нибудь?"
                    show miel happy at left, listening
                    show father smile at right, speaking
                    father "Конечно. Рыбалка — целая наука."
                    show father smile at right, listening
                "Нет, это скучно...":
                    show miel happy at left, speaking
                    miel_char "Честно? Скучновато. Но я рада, что помогла тебе."
                    show miel happy at left, listening
                    show father smile at right, speaking
                    father "И то хлеб. Не всем же любить сети."
                    show father smile at right, listening
                    show miel happy at left, speaking
                    miel_char "Зато я могу отнести улов маме!"
                    show miel happy at left, listening
                    show father smile at right, speaking
                    father "Точно. Мама будет рада."
                    show father smile at right, listening

            $ talked_to_father_help = True
            $ relation_father += 5
            jump father_menu

        # ------------------------------------------------------------
        #   ВОПРОС: МОРЕ И ДРУГИЕ ЗЕМЛИ
        # ------------------------------------------------------------
        "Спросить о море и других землях" if not talked_to_father_tales:
            show miel thoughtful at left, speaking
            miel_char "Пап, а что там, за горизонтом? Ты когда-нибудь хотел уплыть?"
            show miel thoughtful at left, listening
            "Ты долго смотришь на горизонт, где море сливается с небом."
            show father smile at right, speaking
            father "Когда-то и я мечтал увидеть те земли, Миэль."
            father "Купцы рассказывали о городах с башнями до облаков, о летающих кораблях."
            show father smile at right, listening
            show miel happy at left, speaking
            miel_char "Летающие корабли? Как у магов в сказках? А люди там такие же, как мы?"
            show miel happy at left, listening
            "Его голос похож на шёпот прибоя."
            show father smile at right, speaking
            father "Не знаю, звёздочка. Но потом я понял: На край света не доплыть."
            father "Это миг, когда перестаёшь искать и начинаешь ценить то, что рядом."
            father "У нас есть остров, семья, свобода. А остальное — лишь песни у костра."
            show father smile at right, listening
            show miel thoughtful at left, speaking
            miel_char "Значит, наше счастье здесь? Но почему тогда ты иногда смотришь на море с грустью?"
            show miel thoughtful at left, listening
            "Отец мягко треплет тебя по голове."
            show father smile at right, speaking
            father "Потому что даже счастливые иногда вспоминают несбывшееся. Но это не страшно."
            show father smile at right, listening
            "Ты задумываешься. Слова отца звучат горько и сладко одновременно."
            $ talked_to_father_tales = True
            $ relation_father += 1
            jump father_menu

        # ------------------------------------------------------------
        #   ВОПРОС: МОЛОДОСТЬ ОТЦА
        # ------------------------------------------------------------
        "Спросить о его молодости" if not talked_to_father_youth:
            show miel happy at left, speaking
            miel_char "Пап, а каким ты был в моём возрасте? Таким же непослушным?"
            show miel happy at left, listening
            show father smile at right, speaking
            father "Ох, я был сорванцом! Лазил по скалам, нырял в пещеры."
            father "Однажды даже попробовал приручить акулу."
            show father smile at right, listening
            show miel scared at left, speaking
            miel_char "Акулу?! Ты шутишь? Она же огромная!"
            show miel scared at left, listening
            "Он смеётся, и смех этот похож на рокот далёкого грома."
            show father smile at right, speaking
            father "Она щёлкнула зубами у самого хвоста! Я еле успел уплыть."
            father "Бабушка твердила: 'Са'Марр, ты слишком рискуешь!'"
            father "Но я всегда чуял грань. И ты учись её чувствовать."
            show father smile at right, listening
            show miel thoughtful at left, speaking
            miel_char "А как понять, где грань? Иногда так хочется попробовать всё."
            show miel thoughtful at left, listening
            "Отец легонько щёлкает тебя по носу."
            show father smile at right, speaking
            father "У тебя моя кровь, звёздочка. Ты тоже будешь искать приключений."
            father "Просто обещай возвращаться домой."
            show father smile at right, listening
            show miel happy at left, speaking
            miel_char "Обещаю. Я всегда буду возвращаться к тебе и маме."
            show miel happy at left, listening
            $ talked_to_father_youth = True
            $ relation_father += 4
            jump father_menu

        # ------------------------------------------------------------
        #   ВОПРОС: ВЕЛИКАНЫ
        # ------------------------------------------------------------
        "Спросить о великанах" if not talked_to_father_giants:
            show miel thoughtful at left, speaking
            miel_char "Кве рассказывала, что под островом спят великаны. Это правда?"
            show miel thoughtful at left, listening
            "Ты вспоминаешь рассказы Кве и решаешься спросить."
            "Отец на мгновение замолкает, глядя на песок."
            show father smile at right, speaking
            father "Кве рассказывала? Старые легенды..."
            father "Говорят, под островом спят великаны из камня и ветра."
            father "Их дыхание — приливы, а сны — бури."
            show father smile at right, listening
            show miel thoughtful at left, speaking
            miel_char "Значит, когда море волнуется, это они ворочаются во сне?"
            show miel thoughtful at left, listening
            "Он поворачивается к тебе, и в его глазах ты видишь тень сомнения."
            show father smile at right, speaking
            father "Может быть. Если они проснутся, мир изменится."
            father "Но я думаю, это лишь сказки, чтобы мы не забывали, как хрупок наш покой."
            show father smile at right, listening
            show miel thoughtful at left, speaking
            miel_char "Я не хочу, чтобы они просыпались. Мне нравится наш мир."
            show miel thoughtful at left, listening
            "Ты чувствуешь: он хочет верить, что это неправда."

            # ------------------------------------------------------------
            #   ВЫБОР О ВЕЛИКАНАХ
            # ------------------------------------------------------------
            menu:
                "А ты хотела бы увидеть настоящего великана?"

                "Да, это страшно, но интересно.":
                    show miel happy at left, speaking
                    miel_char "Наверное, да. Хоть одним глазком взглянуть, какие они."
                    show miel happy at left, listening
                    show father smile at right, speaking
                    father "Любопытство снова победило. Вся в меня."
                    show father smile at right, listening
                    show miel happy at left, speaking
                    miel_char "Может, однажды я их увижу. Но только с тобой."
                    show miel happy at left, listening
                    show father smile at right, speaking
                    father "Посмотрим, звёздочка. А пока будем жить спокойно."
                    show father smile at right, listening
                "Нет, пусть спят вечно.":
                    show miel sad at left, speaking
                    miel_char "Нет. Вдруг они раздавят наш остров? Не надо."
                    show miel sad at left, listening
                    show father smile at right, speaking
                    father "Не бойся, звёздочка. Пока мы верим в свой дом, он устоит."
                    show father smile at right, listening
                    show miel sad at left, speaking
                    miel_char "Пусть спят. Наш остров самый лучший."
                    show miel sad at left, listening
                    show father smile at right, speaking
                    father "Согласен. Нам и здесь хорошо."
                    show father smile at right, listening

            $ talked_to_father_giants = True
            $ relation_father += 2
            jump father_menu

        # ------------------------------------------------------------
        #   ПРОСТО ПОСИДЕТЬ РЯДОМ
        # ------------------------------------------------------------
        "Просто посидеть рядом":
            if not father_sit_together_talk:
                show miel happy at left, speaking
                miel_char "Можно я просто побуду с тобой? Ничего не говорить."
                show miel happy at left, listening
                "Отец кивает и приобнимает тебя одной рукой."
                "Ты прижимаешься к нему. Его шерсть пахнет солнцем и морем."
                "Он ничего не говорит, лишь тихо мурлычет, как большой кот."
                "Вы смотрите на волны. Чайки кричат в вышине."
                "В этот миг ты понимаешь: счастье — это просто быть рядом."

                # ------------------------------------------------------------
                #   МЫСЛИ У МОРЯ
                # ------------------------------------------------------------
                menu:
                    "О чём ты думаешь, глядя на море?"

                    "О том, как здесь хорошо.":
                        show miel happy at left, speaking
                        miel_char "Просто как спокойно и красиво. Я люблю наш остров."
                        show miel happy at left, listening
                        show father smile at right, speaking
                        father "Я тоже, звёздочка. Больше всего на свете."
                        show father smile at right, listening
                        show miel happy at left, speaking
                        miel_char "Спасибо, пап. Мне хорошо с тобой."
                        show miel happy at left, listening
                        show father smile at right, speaking
                        father "И мне, звёздочка. Иди, приключения ждут."
                        show father smile at right, listening
                    "О будущем. Что нас ждёт?":
                        show miel thoughtful at left, speaking
                        miel_char "Интересно, что будет дальше. Какими мы станем."
                        show miel thoughtful at left, listening
                        show father smile at right, speaking
                        father "Будущее — как море. Никогда не знаешь, что принесёт волной. Но мы встретим его вместе."
                        show father smile at right, listening
                        show miel thoughtful at left, speaking
                        miel_char "Я тоже верю, что всё будет хорошо."
                        show miel thoughtful at left, listening
                        show father smile at right, speaking
                        father "Главное — держаться вместе."
                        show father smile at right, listening
                $ father_sit_together_talk = True
            else:
                show miel happy at left, listening
                show father smile at right, speaking
                father "Опять пришла посидеть? Ну иди сюда, моя звёздочка."
                show father smile at right, listening
                "Ты снова садишься рядом с отцом. Он молча обнимает тебя."
                "Вы смотрите на волны. Его тепло и запах соли — всё, что нужно."
            jump father_menu

        # ------------------------------------------------------------
        #   ЗАВЕРШЕНИЕ РАЗГОВОРА
        # ------------------------------------------------------------
        "Закончить разговор":
            show miel happy at left, speaking
            miel_char "Спасибо, пап. Я пойду, ещё кое-что сделаю."
            show miel happy at left, listening
            "Ты встаёшь и обнимаешь его. Отец прижимает тебя к себе."
            show father smile at right, speaking
            father "Возвращайся, когда захочешь, звёздочка."
            show father smile at right, listening
            "Ты киваешь и уходишь, чувствуя на спине его тёплый взгляд."
            hide father smile
            hide miel
            return