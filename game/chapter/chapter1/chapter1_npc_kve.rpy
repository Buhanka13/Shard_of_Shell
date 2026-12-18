# chapter1_npc_kve.rpy

# ============================================================
#   ГЛАВА 1: ДИАЛОГИ С КВЕ (Старуха-птица)
#   Переработано: живые фразы, завершающие реплики, новые темы
#   Эмоции Миэль приведены к доступным (happy, thoughtful, sad, angry, scared)
# ============================================================

# ------------------------------------------------------------
#   ДИАЛОГИ С КВЕ
# ------------------------------------------------------------
label kve_talk:
    if not kve_first_talk:
        show miel happy at left, listening
        show kve smile at right, listening
        "Кве сидит у костра, перебирая сухие ветки. Её перья отливают серебром."
        show kve smile at right, speaking
        kve "Подойди, дитя. Я знала, что ты придёшь. Садись к огню."
        show kve smile at right, listening
        "Её голос похож на шуршание сухих листьев — тихий, но отчётливый."
        "Ты садишься на циновку, чувствуя тепло костра и запах трав."
        show kve smile at right, speaking
        kve "У меня мало времени, но я должна передать тебе то, что хранила годы."
        kve "О чём ты хочешь спросить старую Кве?"
        show kve smile at right, listening
        $ kve_first_talk = True
    else:
        show miel happy at left, listening
        show kve smile at right, speaking
        kve "Вернулась, маленькая искательница? Что хочешь узнать на этот раз?"
        show kve smile at right, listening
        show miel happy at left, speaking
        miel_char "Да так, хотела поговорить. Или спросить совета."
        show miel happy at left, listening

    menu kve_menu:
        "Что ты хочешь спросить или сделать?"

        # ------------------------------------------------------------
        #   ПОСЛУШАТЬ ПЕСНЮ
        # ------------------------------------------------------------
        "Послушать песню" if not talked_to_kve:
            show miel happy at left, speaking
            miel_char "Тётя Кве, ты обещала мне песню. Спой, пожалуйста."
            show miel happy at left, listening
            show kve smile at right, speaking
            kve "Ты пришла за песней. Я знала это."
            kve "Песня укажет путь, даже в темноте. Слушай сердцем."
            "Она закрывает глаза и начинает напевать."
            "Мелодия течёт, как вода, — то грустная, то светлая."
            kve "Это песня о коте, который уплыл за горизонт."
            kve "Он искал край света, но нашёл лишь своё собственное сердце."
            "Ты слушаешь, затаив дыхание."
            kve "Запомни эту песню. Она будет твоим проводником, когда ты потеряешься."
            show kve smile at right, listening
            show miel happy at left, speaking
            miel_char "Я запомню. Она грустная, но добрая."
            show miel happy at left, listening
            $ talked_to_kve = True
            $ relation_kve += 5
            jump kve_menu

        # ------------------------------------------------------------
        #   ПЕРЕДАТЬ ПРИВЕТ ОТ МАТЕРИ
        # ------------------------------------------------------------
        "Передать привет от матери" if talked_to_mother and not q_greeting:
            show miel happy at left, speaking
            miel_char "Мама просила передать тебе привет, Кве."
            show miel happy at left, listening
            show kve smile at right, speaking
            kve "Скажи ей, что я приду на совет. Я знаю, о чём хотят говорить старейшины."
            "В её крыльях появляется гладкий камешек, тёплый на ощупь."
            kve "А это тебе. Он хранит память о море. Носи с собой."
            show kve smile at right, listening
            show miel happy at left, speaking
            miel_char "Ой, он правда тёплый! Спасибо, Кве."
            show miel happy at left, listening
            $ q_greeting = True
            $ island_quests_done += 1
            $ inventory_items.append("камешек удачи")
            jump kve_menu

        # ------------------------------------------------------------
        #   ПОМОЧЬ ПОЧИНИТЬ КРЫШУ (НАЧАЛО КВЕСТА)
        # ------------------------------------------------------------
        "Помочь починить крышу" if not q_repair_roof and not q_repair_roof_done:
            show miel thoughtful at left, speaking
            miel_char "Тётя Кве, у тебя крыша течёт. Хочешь, я починю?"
            show miel thoughtful at left, listening
            show kve smile at right, speaking
            kve "Ох, дитя. Крыша течёт уже месяц. Молодёжь занята, а я стара."
            kve "Принесёшь свежие пальмовые листья и крепкие лианы?"
            kve "Я поделюсь орехами и расскажу одну тайну."
            show kve smile at right, listening
            show miel happy at left, speaking
            miel_char "Конечно! Я мигом."
            show miel happy at left, listening
            $ q_repair_roof = True
            jump kve_menu

        # ------------------------------------------------------------
        #   СКАЗАТЬ, ЧТО ПОЧИНИЛА КРЫШУ (ЗАВЕРШЕНИЕ КВЕСТА)
        # ------------------------------------------------------------
        "Сказать, что починила крышу" if q_repair_roof_done and not talked_to_kve_roof:
            show miel happy at left, speaking
            miel_char "Кве, я починила крышу! Теперь не протечёт."
            show miel happy at left, listening
            show kve smile at right, speaking
            kve "Ты сделала это! Спасибо, дитя."
            "Она обнимает тебя — её крылья сухие и лёгкие."
            kve "За это я расскажу тайну. На северной стороне есть бухта с жемчугом."
            kve "Но будь осторожна — там сильные течения."
            show kve smile at right, listening
            show miel happy at left, speaking
            miel_char "Бухта с жемчугом? Я запомню."
            show miel happy at left, listening
            $ talked_to_kve_roof = True
            $ island_quests_done += 1
            jump kve_menu

        # ------------------------------------------------------------
        #   СПРОСИТЬ ПРО СВЕТЯЩИЙСЯ МОХ (НАЧАЛО КВЕСТА)
        # ------------------------------------------------------------
        "Спросить про светящийся мох" if q_repair_roof_done and not q_glowing_moss_asked:
            show miel happy at left, speaking
            miel_char "Кве, а в пещере есть что-то волшебное?"
            show miel happy at left, listening
            show kve smile at right, speaking
            kve "Есть, дитя. В глубине пещеры растёт мох, что светится в темноте."
            kve "Он впитывает магию земли. Принесёшь немного для моих свитков?"
            kve "Я щедро отблагодарю."
            show kve smile at right, listening
            show miel happy at left, speaking
            miel_char "Светящийся мох? Похоже на сказку. Я найду."
            show miel happy at left, listening
            $ q_glowing_moss_asked = True
            jump kve_menu

        # ------------------------------------------------------------
        #   ОТДАТЬ СВЕТЯЩИЙСЯ МОХ (ЗАВЕРШЕНИЕ КВЕСТА)
        # ------------------------------------------------------------
        "Отдать светящийся мох" if q_glowing_moss and not talked_to_kve_moss_done:
            show miel happy at left, speaking
            miel_char "Вот, Кве. Я нашла мох. Он правда светится!"
            show miel happy at left, listening
            show kve smile at right, speaking
            kve "Ох, дитя, ты чудо! Такой яркий, такой свежий."
            kve "Теперь мои свитки будут светиться даже в самую тёмную ночь."
            "Кве даёт тебе горсть орехов и гладит по голове."
            show kve smile at right, listening
            show miel happy at left, speaking
            miel_char "Приятно помогать. Приду ещё, если что."
            show miel happy at left, listening
            $ talked_to_kve_moss_done = True
            $ island_quests_done += 1
            $ inventory_items.append("орехи")
            jump kve_menu

        # ------------------------------------------------------------
        #   ПОПРОСИТЬ БУМАГУ И УГОЛЬ
        # ------------------------------------------------------------
        "Попросить бумагу и уголь" if q_ancient_script and not has_paper_coal:
            show miel happy at left, speaking
            miel_char "Кве, в пещере есть древняя надпись. Мне нужны уголь и бумага, чтобы её скопировать."
            show miel happy at left, listening
            show kve smile at right, speaking
            kve "Ах, ты нашла письмена? Это хорошо. У меня как раз есть кусок пергамента и угольный стержень."
            kve "Держи, дитя. Только будь аккуратна — древние знаки не любят грубости."
            show kve smile at right, listening
            show miel happy at left, speaking
            miel_char "Спасибо, Кве! Я сделаю оттиск."
            show miel happy at left, listening
            $ has_paper_coal = True
            $ inventory_items.append("бумага и уголь")
            jump kve_menu

        # ------------------------------------------------------------
        #   СПРОСИТЬ ПРО СТАРУЮ МОНЕТУ
        # ------------------------------------------------------------
        "Спросить про старую монету" if found_ancient_coin and not talked_to_kve_coin:
            show miel happy at left, speaking
            miel_char "Кве, я нашла старую монету. Ты знаешь, что на ней?"
            show miel happy at left, listening
            show kve smile at right, speaking
            kve "Дай-ка взглянуть, дитя."
            "Кве берёт монету в когти, щурится, вертит её."
            kve "Это монета древних мореходов. Говорят, такие приносили удачу в плавании."
            kve "Оставь её себе. Она может пригодиться, когда ты отправишься в путь."
            show kve smile at right, listening
            show miel happy at left, speaking
            miel_char "Здорово! Пусть будет у меня."
            show miel happy at left, listening
            $ talked_to_kve_coin = True
            $ relation_kve += 3
            jump kve_menu

        # ------------------------------------------------------------
        #   РАССКАЗ О ВЕЛИКАНАХ
        # ------------------------------------------------------------
        "Расскажи о великанах" if not talked_to_kve_ancient:
            show miel thoughtful at left, speaking
            miel_char "Кве, а великаны правда спят под островом?"
            show miel thoughtful at left, listening
            show kve smile at right, speaking
            kve "Когда-то этот остров был частью великой земли. Здесь жили великаны из камня и ветра."
            kve "Их дыхание — приливы, а сны — бури. Они спят до сих пор."
            show kve smile at right, listening
            show miel thoughtful at left, speaking
            miel_char "А что будет, если они проснутся?"
            show miel thoughtful at left, listening
            kve "Мир переродится. Но пока мы помним их, они спят спокойно."
            show miel thoughtful at left, speaking
            miel_char "Тогда я не забуду. Буду помнить, чтобы они спали."
            show miel thoughtful at left, listening
            kve "Хорошо, дитя. Память — наша сила."
            $ talked_to_kve_ancient = True
            $ relation_kve += 3
            jump kve_menu

        # ------------------------------------------------------------
        #   ПРОРОЧЕСТВО О БУДУЩЕМ
        # ------------------------------------------------------------
        "Что меня ждёт в будущем?" if not talked_to_kve_prophecy:
            show miel thoughtful at left, speaking
            miel_char "Кве, ты видишь будущее? Что меня ждёт?"
            show miel thoughtful at left, listening
            show kve smile at right, speaking
            kve "Я вижу неясно, дитя. Тени прошлого и будущего смешиваются."
            kve "Но чувствую: тебя ждёт долгая дорога. Ты покинешь остров, но вернёшься — не одна."
            show kve smile at right, listening
            kve "Но я могу ошибаться, дитя. Будущее — как вода: течёт туда, куда его направят."
            show miel thoughtful at left, speaking
            miel_char "Долгая дорога... Это страшно, но интересно."
            show miel thoughtful at left, listening
            kve "Не бойся темноты — она учит нас свету."
            $ talked_to_kve_prophecy = True
            $ relation_kve += 4
            jump kve_menu

        # ------------------------------------------------------------
        #   СПОЙ ЕЩЁ
        # ------------------------------------------------------------
        "Спой ещё" if talked_to_kve:
            show miel happy at left, speaking
            miel_char "Кве, спой ещё что-нибудь. Пожалуйста."
            show miel happy at left, listening
            show kve smile at right, speaking
            kve "Хорошо. Есть у меня песня о звёздах."
            "Она поёт, и голос заполняет всё вокруг."
            "Ты видишь, как в воздухе загораются искры света."
            kve "В каждом из нас горит искра неба."
            show kve smile at right, listening
            show miel happy at left, speaking
            miel_char "Как красиво... Спасибо, Кве."
            show miel happy at left, listening
            $ relation_kve += 5
            jump kve_menu

        # ------------------------------------------------------------
        #   РАССКАЗ О МОЛОДОСТИ КВЕ
        # ------------------------------------------------------------
        "Расскажи о своей молодости" if not talked_to_kve_youth:
            show miel happy at left, speaking
            miel_char "Кве, а ты была молодой? Какой?"
            show miel happy at left, listening
            show kve smile at right, speaking
            kve "Я летала, дитя. Высоко, к самым облакам. Мои крылья знали ветер."
            "Её голос становится тише."
            kve "Теперь я храню песни вместо полётов. Но я не жалуюсь."
            show miel thoughtful at left, speaking
            miel_char "А почему ты перестала летать?"
            show miel thoughtful at left, listening
            kve "Годы взяли своё. Но дух мой всё ещё в небе."
            $ talked_to_kve_youth = True
            $ relation_kve += 4
            jump kve_menu

        # ------------------------------------------------------------
        #   ПОЧЕМУ КВЕ ОДНА
        # ------------------------------------------------------------
        "Почему ты одна?" if not talked_to_kve_alone:
            show miel sad at left, speaking
            miel_char "Кве, а почему ты живёшь одна? Тебе не грустно?"
            show miel sad at left, listening
            show kve smile at right, speaking
            kve "Я не одна, дитя. Со мной мои песни и духи предков."
            "Она смотрит на огонь."
            kve "Иногда одиночество — это плата за знание. Но я не жалею."
            show miel thoughtful at left, speaking
            miel_char "Теперь у тебя есть я. Я буду приходить."
            show miel thoughtful at left, listening
            kve "Ты добрая, Миэль. Это ценнее любых знаний."
            $ talked_to_kve_alone = True
            $ relation_kve += 5
            jump kve_menu

        # ------------------------------------------------------------
        #   ЗАВЕРШЕНИЕ РАЗГОВОРА
        # ------------------------------------------------------------
        "Закончить разговор":
            show miel happy at left, speaking
            miel_char "Спасибо, Кве. Я ещё приду."
            show miel happy at left, listening
            kve "Иди, дитя. И помни: песни живут в тех, кто их поёт."
            hide kve smile
            hide miel
            return