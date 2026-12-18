# chapter1_npc_mother.rpy

# ============================================================
#   ГЛАВА 1: ДИАЛОГИ С МАТЕРЬЮ (Тира)
#   Полная версия с выбором про отвар и плавными переходами
#   Эмоции Миэль приведены к доступным (happy, thoughtful, sad, angry, scared)
# ============================================================

# ------------------------------------------------------------
#   ДИАЛОГИ С МАТЕРЬЮ
# ------------------------------------------------------------
label mother_talk:
    # ------------------------------------------------------------
    #   ПЕРВОЕ ЗНАКОМСТВО
    # ------------------------------------------------------------
    if not mother_first_talk:
        show miel happy at left, listening
        show mother smile at right, listening
        "Мать поднимает голову от горшка с травами. От неё исходит аромат мяты и дыма."
        show mother smile at right, speaking
        mother "А, это ты, моя хорошая. Я как раз думала о тебе."
        mother "Садись поближе к огню. Налить тебе отвара?"
        show mother smile at right, listening

        # ------------------------------------------------------------
        #   ВЫБОР: ОТВАР
        # ------------------------------------------------------------
        menu:
            "Налить тебе отвара?"

            "Да, пожалуйста":
                show miel happy at left, speaking
                miel_char "Да, пожалуйста. Пахнет замечательно."
                show miel happy at left, listening
                "Она протягивает тебе тёплую кружку. Отвар горьковатый, но приятно согревает."
            "Нет, я не хочу":
                show miel thoughtful at left, speaking
                miel_char "Спасибо, мам, я пока не хочу."
                show miel thoughtful at left, listening
                mother "Как хочешь, звёздочка. Просто грейся у огня."
                "Ты протягиваешь руки к огню. Тепло медленно разливается по телу."

        show mother smile at right, speaking
        mother "Ты сегодня много бегала по острову."
        if has_visited_cliffs and has_visited_cave:
            mother "Я слышала, ты добралась до скал и даже заглянула в пещеру."
            mother "Это очень смело с твоей стороны. Но старые ходы опасны — там может обрушиться потолок."
        elif has_visited_cliffs:
            mother "Я видела, как ты карабкалась на скалы. Ветер там сильный, но ты ловкая."
        elif has_visited_cave:
            mother "Говорят, ты заглянула в пещеру. Иногда там бывают осыпи, будь осторожна."
        else:
            mother "Ты наверняка нашла себе приключений. Остров полон чудес."
        show mother smile at right, listening
        show miel happy at left, speaking
        miel_char "Я осторожна, мам. Но так интересно всё исследовать!"
        show miel happy at left, listening
        "Мать улыбается и поправляет выбившуюся прядь твоей шерсти."
        show mother smile at right, speaking
        mother "Ты унаследовала моё любопытство. Только обещай, что всегда будешь возвращаться домой."
        mother "Хочешь рассказать мне, что ты видела, или, может, спросить о чём-то?"
        show mother smile at right, listening
        $ mother_first_talk = True
    else:
        show miel happy at left, listening
        show mother smile at right, speaking
        mother "Снова пришла, моя звёздочка? Я рада. Что ты хочешь обсудить?"
        show mother smile at right, listening
        show miel happy at left, speaking
        miel_char "Да так, хотела побыть с тобой. Или спросить кое-что."
        show miel happy at left, listening

    # ------------------------------------------------------------
    #   ГЛАВНОЕ МЕНЮ МАТЕРИ
    # ------------------------------------------------------------
    menu mother_menu:
        "Что ты хочешь спросить или сделать?"

        # ------------------------------------------------------------
        #   ВОПРОС О ТРАВАХ И ЛЕКАРСТВАХ
        # ------------------------------------------------------------
        "Спросить о травах и лекарствах" if not talked_to_mother_herbs:
            show miel happy at left, speaking
            miel_char "Мам, а что это за травы? Они вкусно пахнут."
            show miel happy at left, listening
            show mother smile at right, speaking
            mother "Это зверобой и чабрец. Из них получается отвар от лихорадки."
            mother "Зверобой нужно собирать утром, когда роса уже сошла, но солнце ещё не печёт."
            "Она протягивает тебе сухой листок, и ты чувствуешь его терпкий аромат."
            mother "Запомни: горсть листьев заливаешь кипятком и настаиваешь ровно три минуты."
            mother "Передержишь — станет горьким и потеряет силу."
            show miel thoughtful at left, speaking
            miel_char "Три минуты — это долго? А если не уследить?"
            show miel thoughtful at left, listening
            mother "Лучше следить. Это знание передаётся в нашей семье из поколения в поколение."
            mother "А вот мята, что сушится у входа, помогает от болей в животе и успокаивает тревогу."
            show miel happy at left, speaking
            miel_char "Значит, если мне страшно, можно просто понюхать мяту?"
            show miel happy at left, listening
            mother "Можно. Но ещё лучше — прийти ко мне и поговорить."
            mother "Растения — живые. Бери только то, что нужно, и благодари землю за её дары."

            # ------------------------------------------------------------
            #   ПРЕДЛОЖЕНИЕ СОБРАТЬ ТРАВЫ
            # ------------------------------------------------------------
            menu:
                "Кстати, хочешь как-нибудь сама собрать эти травы для меня?"

                "Да, хочу научиться!":
                    show miel happy at left, speaking
                    miel_char "Очень хочу! Ты покажешь, где они растут?"
                    show miel happy at left, listening
                    mother "Покажу, когда пойдём вместе к водопаду. Там целая поляна."
                "Нет, я, наверное, всё перепутаю.":
                    show miel thoughtful at left, speaking
                    miel_char "Вдруг я сорву не то? Лучше ты сама, мам."
                    show miel thoughtful at left, listening
                    mother "Ничего, ошибаться — не страшно. Но если не хочешь, я не настаиваю."

            $ talked_to_mother_herbs = True
            $ relation_mother += 3
            jump mother_menu

        # ------------------------------------------------------------
        #   ВОПРОС О ЕЁ МОЛОДОСТИ
        # ------------------------------------------------------------
        "Спросить о её молодости" if not talked_to_mother_youth:
            show miel happy at left, speaking
            miel_char "Мам, а какой ты была, когда была маленькой?"
            show miel happy at left, listening
            show mother smile at right, speaking
            mother "Ох, бабушка говорила, что я рождена с ветром в душе."
            "Её глаза мечтательно блестят."
            mother "Я бегала по скалам, ныряла в мангры, однажды даже попыталась доплыть до соседнего острова."
            show miel happy at left, speaking
            miel_char "До соседнего острова?! Одна? Тебя не наказали?"
            show miel happy at left, listening
            mother "Отец поймал меня и отшлёпал. Но я знала, что он прав."
            mother "Я была слишком маленькой. Но любопытство — это дар."
            mother "Ты унаследовала его от меня. Просто всегда возвращайся домой."
            show miel happy at left, speaking
            miel_char "Обещаю. А ты расскажешь мне ещё как-нибудь про свои приключения?"
            show miel happy at left, listening
            mother "Конечно. Каждый раз новую историю."

            # ------------------------------------------------------------
            #   ПРЕДЛОЖЕНИЕ ПРО СОСЕДНИЙ ОСТРОВ
            # ------------------------------------------------------------
            menu:
                "А ты сама хотела бы попробовать доплыть до соседнего острова?"

                "Да, это было бы приключение!":
                    show miel happy at left, speaking
                    miel_char "Конечно! Только на большой лодке и с тобой."
                    show miel happy at left, listening
                    mother "Когда-нибудь, может, и сходим вместе. Но сначала подрасти."
                    show miel happy at left, speaking
                    miel_char "Я тоже хочу когда-нибудь поплавать на лодке! Обещаешь взять меня?"
                    show miel happy at left, listening
                    mother "Конечно, возьму. Когда подрастёшь."
                "Нет, я лучше здесь останусь.":
                    show miel happy at left, speaking
                    miel_char "Мне и тут хорошо. Зачем уплывать?"
                    show miel happy at left, listening
                    mother "Твоё право. Остров — наш дом, и этого достаточно."
                    show miel thoughtful at left, speaking
                    miel_char "Хотя... может, когда-нибудь и решусь. Но не сейчас."
                    show miel thoughtful at left, listening
                    mother "Решишь, когда будешь готова."

            $ talked_to_mother_youth = True
            $ relation_mother += 4
            jump mother_menu

        # ------------------------------------------------------------
        #   ВОПРОС О НАДЕЖДАХ НА МИЭЛЬ
        # ------------------------------------------------------------
        "Спросить о её надеждах на меня" if not talked_to_mother_hopes:
            show miel thoughtful at left, speaking
            miel_char "Мам, а какой ты меня видишь, когда я вырасту?"
            show miel thoughtful at left, listening
            "Мать задумывается, и в её глазах появляется глубокая нежность."
            show mother smile at right, speaking
            mother "Я вижу тебя сильной, дочка. Может, целительницей, как я."
            mother "А может, ты найдёшь свой собственный путь. Ты умеешь слушать."
            "Она берёт твою ладонь в свои."
            mother "Я хочу, чтобы ты была счастлива. Нашла своё место в этом мире."
            show miel thoughtful at left, speaking
            miel_char "А если моё место где-то далеко? Ты будешь скучать?"
            show miel thoughtful at left, listening
            "Мать сжимает твои пальцы."
            mother "Буду. Но я верю, что ты справишься. У тебя смелое сердце."
            $ talked_to_mother_hopes = True
            $ relation_mother += 5
            jump mother_menu

        # ------------------------------------------------------------
        #   ВОПРОС О ЕЁ СТРАХАХ
        # ------------------------------------------------------------
        "Спросить о её страхах" if not talked_to_mother_fears:
            show miel sad at left, speaking
            miel_char "Мам, а ты чего-нибудь боишься? Ты всегда такая спокойная."
            show miel sad at left, listening
            "Мать замолкает, глядя в огонь. Тени пляшут на её лице."
            show mother smile at right, speaking
            mother "Боюсь, дочка. Что однажды я не смогу защитить тебя."
            mother "Мир меняется. Даже этот остров не вечен."
            "Она обнимает тебя за плечи."
            mother "Но что бы ни случилось, мы всегда будем любить тебя. Даже если нас не будет рядом."
            show miel sad at left, speaking
            miel_char "Не говори так! Вы всегда будете рядом."
            show miel sad at left, listening
            "Ты замечаешь, как в её глазах блестят слёзы, но она улыбается."

            # ------------------------------------------------------------
            #   СТРАХИ МИЭЛЬ
            # ------------------------------------------------------------
            menu:
                "А ты сама чего-нибудь боишься, звёздочка?"

                "Иногда боюсь темноты.":
                    show miel thoughtful at left, speaking
                    miel_char "Иногда, когда просыпаюсь ночью и вокруг тихо-тихо..."
                    show miel thoughtful at left, listening
                    mother "Темнота — это всего лишь отсутствие света. А свет всегда возвращается."
                    "Мать обнимает тебя, и ты чувствуешь, как темнота отступает."
                    show miel happy at left, speaking
                    miel_char "С тобой не страшно."
                    show miel happy at left, listening
                    mother "Иди ко мне, моя храбрая девочка."
                "Я стараюсь ничего не бояться!":
                    show miel happy at left, speaking
                    miel_char "Я хочу быть храброй, как ты и папа."
                    show miel happy at left, listening
                    mother "Храбрость — это не отсутствие страха, а умение идти вперёд, несмотря на него."
                    show miel happy at left, speaking
                    miel_char "Ты права. Я буду смелой."
                    show miel happy at left, listening
                    mother "Ты уже смелая, звёздочка."

            $ talked_to_mother_fears = True
            $ relation_mother += 6
            jump mother_menu

        # ------------------------------------------------------------
        #   ВОПРОС О ЛЮБВИ С ОТЦОМ
        # ------------------------------------------------------------
        "Спросить о её любви с отцом" if not talked_to_mother_love:
            show miel happy at left, speaking
            miel_char "Мам, а как вы с папой встретились? Расскажи!"
            show miel happy at left, listening
            "Мать улыбается, и в её глазах зажигается тёплый свет."
            show mother smile at right, speaking
            mother "Ох, это забавная история. Я собирала травы у водопада."
            mother "А он упал в воду, пытаясь поймать рыбу. Мокрый, смущённый и такой смешной."
            show miel happy at left, speaking
            miel_char "Папа упал в воду? Он такой сильный, и вдруг — шлёп!"
            show miel happy at left, listening
            mother "Я помогла ему выбраться и рассмеялась. А он посмотрел на меня, и всё."
            mother "С тех пор мы не расставались. Он — моя скала."
            mother "И ты — наша общая звёздочка."
            show miel happy at left, speaking
            miel_char "Как хорошо, что ты помогла ему! А то вдруг он так и остался бы мокрым и грустным."
            show miel happy at left, listening
            $ talked_to_mother_love = True
            $ relation_mother += 4
            jump mother_menu

        # ------------------------------------------------------------
        #   ВОПРОС О РАКУШКЕ-ОБЕРЕГЕ
        # ------------------------------------------------------------
        "Спросить про ракушку на шее" if not talked_to_mother_amulet:
            show miel happy at left, speaking
            miel_char "Мам, а что это за ракушка у тебя? Ты её всегда носишь."
            show miel happy at left, listening
            "Мать касается пальцами старой ракушки на потёртом шнурке."
            show mother smile at right, speaking
            mother "Это мой оберег. Его дала мне бабушка, когда я была не старше тебя."
            mother "Она сказала: 'Носи, дочка. Море принесло мне её, когда я ждала чуда.'"
            mother "Я никогда не снимаю её — она хранит меня от бед."
            show mother smile at right, listening
            show miel thoughtful at left, speaking
            miel_char "Она волшебная? Чувствуешь, как море помогает?"
            show miel thoughtful at left, listening
            mother "Может быть, и волшебная. А может, просто напоминает, что я не одна."
            "Мать смотрит на тебя с нежностью и легонько сжимает ракушку в ладони."
            mother "Когда-нибудь я отдам её тебе. Но пока пусть побудет со мной."
            show miel happy at left, speaking
            miel_char "Я запомню. Ты самая смелая с ней. Даже пираты не страшны."
            show miel happy at left, listening
            mother "Храни тебя Гракунна, звёздочка."
            $ talked_to_mother_amulet = True
            $ relation_mother += 4
            jump mother_menu

        # ------------------------------------------------------------
        #   ПОПРОСИТЬ СОВЕТА
        # ------------------------------------------------------------
        "Попросить совета" if not talked_to_mother_advice:
            show miel thoughtful at left, speaking
            miel_char "Мам, мне иногда тревожно. Что делать, когда не знаешь, как поступить?"
            show miel thoughtful at left, listening
            "Мать внимательно смотрит на тебя и берёт за руку."
            show mother smile at right, speaking
            mother "Слушай своё сердце, дочка. Оно знает путь, даже если разум сомневается."
            mother "Смотри вокруг, учись у других. Каждый человек — это книга."
            mother "И не бойся ошибаться. Ошибки — это уроки."
            show miel thoughtful at left, speaking
            miel_char "А если я сделаю что-то очень плохое? Меня простят?"
            show miel thoughtful at left, listening
            "Мать гладит тебя по щеке."
            show mother smile at right, speaking
            mother "Тот, кто любит, всегда простит. Главное — научиться прощать себя."
            mother "Ты справишься. Я верю в тебя."
            $ talked_to_mother_advice = True
            $ relation_mother += 3
            jump mother_menu

        # ------------------------------------------------------------
        #   СХОДИТЬ К КВЕ, КАК ПРОСИЛА МАТЬ
        # ------------------------------------------------------------
        "Сходить к Кве, как ты просила" if not talked_to_mother and not q_greeting:
            show miel happy at left, speaking
            miel_char "Ты говорила, что Кве ждёт меня. Что ей нужно?"
            show miel happy at left, listening
            show mother smile at right, speaking
            mother "Да, сходи к ней. Она хочет передать тебе что-то важное."
            mother "Кве — последняя из хранителей старых песен."
            mother "Слушай её внимательно. Такие знания не приходят дважды."
            show miel thoughtful at left, speaking
            miel_char "А она расскажет мне что-то страшное? Или весёлое?"
            show miel thoughtful at left, listening
            mother "Может, и то, и другое. Песни, что она хранит, меняют жизнь."
            $ talked_to_mother = True
            jump mother_menu

        # ------------------------------------------------------------
        #   ПРОСТО ОБНЯТЬ МАМУ
        # ------------------------------------------------------------
        "Просто обнять маму":
            if not mother_hug_talk:
                show miel happy at left, listening
                show mother smile at right, listening
                "Ты подходишь и утыкаешься носом в её мягкую шерсть."
                "Она пахнет травами, дымом и домом — этот запах ты помнишь с рождения."
                show miel happy at left, speaking
                miel_char "Ты самая тёплая, мам."
                show miel happy at left, listening
                show mother smile at right, speaking
                mother "А ты — моя звёздочка. Объятия — лучшее лекарство от печалей."
                "Она гладит тебя по голове, и тревоги тают."
                mother "Помни: ты всегда можешь прийти ко мне. Что бы ни случилось."
                show miel happy at left, speaking
                miel_char "Я знаю. И я всегда буду тебя любить."
                show miel happy at left, listening

                # ------------------------------------------------------------
                #   ПОСЛЕ ОБЪЯТИЙ
                # ------------------------------------------------------------
                menu:
                    "Тебе стало легче, родная?"

                    "Да, намного.":
                        show miel happy at left, speaking
                        miel_char "Гораздо легче. Как будто всё плохое ушло."
                        show miel happy at left, listening
                        mother "Вот и хорошо. Приходи, когда захочешь."
                        show miel happy at left, speaking
                        miel_char "Спасибо, мам. Ты лучшая."
                        show miel happy at left, listening
                    "Немножко тревожно всё равно.":
                        show miel thoughtful at left, speaking
                        miel_char "Есть чуть-чуть. Но теперь уже не так страшно."
                        show miel thoughtful at left, listening
                        mother "Это нормально. Главное — ты не одна."
                        show miel thoughtful at left, speaking
                        miel_char "Спасибо, мам. Я знаю."
                        show miel thoughtful at left, listening
                $ mother_hug_talk = True
            else:
                show miel happy at left, listening
                show mother smile at right, listening
                "Ты снова обнимаешь маму. Она отвечает тебе тем же."
                "Несколько мгновений вы стоите молча, и этого достаточно."
            $ relation_mother += 10
            jump mother_menu

        # ------------------------------------------------------------
        #   ЗАВЕРШЕНИЕ РАЗГОВОРА
        # ------------------------------------------------------------
        "Закончить разговор":
            show miel happy at left, speaking
            miel_char "Спасибо, мам. Я ещё приду."
            show miel happy at left, listening
            if not mother_first_talk:
                show mother smile at right, speaking
                mother "Иди, моя хорошая. Не забудь: Кве ждёт. И возвращайся к ужину."
            else:
                show mother smile at right, speaking
                mother "Иди, моя звёздочка. Всегда жду тебя."
            show mother smile at right, listening
            "Ты выходишь, чувствуя на себе её тёплый взгляд."
            # Завершающая маленькая реплика Миэль
            miel_char "До встречи, мам."
            hide mother smile
            hide miel
            return