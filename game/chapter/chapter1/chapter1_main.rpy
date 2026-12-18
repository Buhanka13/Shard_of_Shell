# chapter1_main.rpy

# ============================================================
#   ГЛАВА 1: ГЛАВНЫЙ ЦИКЛ ДЕЙСТВИЙ
#   Живые описания, уникальные сцены для каждого предмета
#   Исправлены анатомические несоответствия (руки/лицо вместо лап/морды)
#   Эмоции Миэль приведены к доступным (happy, thoughtful, sad, angry, scared)
# ============================================================

# ------------------------------------------------------------
#   ТРАНСФОРМАЦИИ ДЛЯ ЭФФЕКТОВ ГОВОРЯЩЕГО
# ------------------------------------------------------------
transform speaking:
    zoom 1.05
    alpha 1.0
    linear 0.2

transform listening:
    zoom 0.9
    alpha 0.6
    linear 0.2

transform normal:
    zoom 1.0
    alpha 1.0
    linear 0.2

# ------------------------------------------------------------
#   НАЧАЛО ГЛАВЫ 1
# ------------------------------------------------------------
label chapter1_start:
    $ _history = True
    window hide
    scene bg_forest with fade
    window show

    "Тёплый песок под ногами. Хвост матери, нечаянно коснувшийся щеки."
    "Сладкий сок манго, капающий с подбородка."
    "Голос отца, который зовёт ужинать."
    "Миэль было девять лет, когда она впервые задумалась о том, что такое счастье."

    "Остров Детей Прибоя лежал в туманах так далеко от большой земли, что даже чайки сбивались с пути."
    "Его не было ни на одной карте — только в памяти тех, кто там родился, и в песнях, которые пели старики у вечерних костров."

    "Сегодня ты будешь исследовать этот остров. Помни: твоя семья и друзья ждут тебя."
    "Но что-то в воздухе висит тревога... Впрочем, это потом."
    "А пока — наслаждайся свободой."

    jump beach

# ------------------------------------------------------------
#   ГЛАВНЫЙ ЦИКЛ ДЕЙСТВИЙ
# ------------------------------------------------------------
label island_actions:
    # Автоматически проверяем награду после выполнения последнего задания.
    if island_quests_done >= 13:
        call check_all_quests

    if attack_started:
        jump attack_scene

    menu:
        "Что ты хочешь сделать?"

        "Посмотреть задания":
            call show_quests
            jump island_actions

        # ------------------------------------------------------------
        #   ОСМОТРЕТЬСЯ НА ПЛЯЖЕ
        # ------------------------------------------------------------
        "Осмотреться" if current_location == "beach":
            call explore_beach
            jump island_actions

        # ------------------------------------------------------------
        #   ПОГОВОРИТЬ С ОТЦОМ
        # ------------------------------------------------------------
        "Поговорить с отцом" if current_location == "beach":
            call father_talk
            jump island_actions

        # ------------------------------------------------------------
        #   ПОГОВОРИТЬ С РЫБАКОМ
        # ------------------------------------------------------------
        "Поговорить с рыбаком" if current_location == "beach":
            call fisher_talk
            jump island_actions

        # ------------------------------------------------------------
        #   ПОКАЗАТЬ РЫБУ ОТЦУ
        # ------------------------------------------------------------
        "Показать рыбу отцу" if current_location == "beach" and q_fish_for_family and not showed_fish_to_father:
            show miel happy at left, listening
            show father smile at right, listening
            "Ты прибегаешь к отцу, держа за хвост самую крупную рыбину. Она ещё блестит."
            show father smile at right, speaking
            father "Ого! Это ты поймала, звёздочка?"
            show father smile at right, listening
            show miel happy at left, speaking
            miel_char "Да! Я стояла тихо-тихо в мангровой воде, и она сама приплыла!"
            show miel happy at left, listening
            "Отец смеётся и хлопает тебя по плечу."
            show father smile at right, speaking
            father "Ай да дочь! Знаешь, что это за рыба?"
            father "Это луфарь. Сильная и хитрая. Если поймал такую, значит, ты уже не просто кошка, а настоящий рыбак."
            show father smile at right, listening
            "Он наклоняется и рассматривает улов."

            menu:
                "Попросить научить ловить ещё":
                    show miel happy at left, speaking
                    miel_char "А можно я завтра с тобой на большую рыбалку?"
                    show miel happy at left, listening
                    show father smile at right, speaking
                    father "Договорились. Выйдем на рассвете, покажу, как ставить сети."
                    show father smile at right, listening
                    $ relation_father += 3
                "Сказать, что хочешь отнести рыбу маме":
                    show miel happy at left, speaking
                    miel_char "Пусть мама зажарит её на ужин!"
                    show miel happy at left, listening
                    show father smile at right, speaking
                    father "Неси. Она будет гордиться не меньше меня."
                    show father smile at right, listening
            "Ты уходишь, а отец ещё долго смотрит тебе вслед, качая головой."
            $ showed_fish_to_father = True
            $ relation_father += 5
            hide father smile
            hide miel
            jump island_actions

        # ------------------------------------------------------------
        #   ПОГОВОРИТЬ С МАТЕРЬЮ
        # ------------------------------------------------------------
        "Поговорить с матерью" if current_location == "hut":
            call mother_talk
            jump island_actions

        # ------------------------------------------------------------
        #   ОТДАТЬ МАТЕРИ ЛЕЧЕБНЫЕ ТРАВЫ
        # ------------------------------------------------------------
        "Отдать матери лечебные травы" if current_location == "hut" and q_herbs and not talked_to_mother_herbs_done:
            show miel happy at left, listening
            show mother smile at right, listening
            "Ты кладёшь пучок трав на стол. Листья уже слегка подвяли, но всё ещё пахнут."
            show mother smile at right, speaking
            mother "Миэль, ты собрала их сама? Дай-ка посмотрю."
            show mother smile at right, listening
            "Мать бережно разбирает стебельки, нюхает."
            show mother smile at right, speaking
            mother "Зверобой свежий, чабрец не пересушен. У тебя талант, дочка."
            mother "Помню, как ты в детстве всё тянула в рот, а я боялась, что ты отравишься."
            show mother smile at right, listening
            show miel happy at left, speaking
            miel_char "Я уже большая! И я знаю, что можно есть, а что нет."
            show miel happy at left, listening
            "Мать улыбается и достаёт из-под стола маленький мешочек."
            show mother smile at right, speaking
            mother "Раз ты теперь травница, держи. Это сушёная мята — будешь заваривать, когда тревожно."
            mother "Но сначала помоги мне перебрать всё, что ты принесла."
            show mother smile at right, listening

            menu:
                "Помочь перебрать травы":
                    show miel happy at left, speaking
                    miel_char "Давай! Научи меня, как отличать хорошие листочки."
                    show miel happy at left, listening
                    show mother smile at right, speaking
                    mother "Смотри: если лист ломается с хрустом — он уже старый, его не берём."
                    mother "А если гнётся и пахнет — годится."
                    show mother smile at right, listening
                    "Вы вместе склоняетесь над столом. Работа спорится."
                    show miel happy at left, speaking
                    miel_char "Я запомню! Теперь я буду твоей помощницей."
                    show miel happy at left, listening
                    $ relation_mother += 2
                "Сказать, что устала":
                    show miel thoughtful at left, speaking
                    miel_char "Мам, а можно я просто посижу? Руки уже болят."
                    show miel thoughtful at left, listening
                    show mother smile at right, speaking
                    mother "Конечно, отдохни. А мяту всё равно возьми — за то, что собрала."
                    show mother smile at right, listening
                    "Мать подмигивает и сама разбирает травы."
            "Ты уходишь с мешочком сушёной мяты. Мать ещё долго сидит над травами, напевая что-то тихое."
            $ talked_to_mother_herbs_done = True
            $ island_quests_done += 1
            $ inventory_items.append("сушёная мята")
            hide mother smile
            hide miel
            jump island_actions

        # ------------------------------------------------------------
        #   ОТДАТЬ МАТЕРИ РАКУШКИ
        # ------------------------------------------------------------
        "Отдать матери ракушки" if current_location == "hut" and q_shells and not talked_to_mother_shells_done:
            show miel happy at left, listening
            show mother smile at right, listening
            "Ты с гордостью высыпаешь на ладонь горсть ракушек."
            "Они переливаются перламутром, и мать на мгновение замирает."
            show mother smile at right, speaking
            mother "Ох, Миэль... Это же редкие витые ракушки. Я такие в детстве собирала."
            show mother smile at right, listening
            show miel happy at left, speaking
            miel_char "А зачем они нужны? Просто красивые?"
            show miel happy at left, listening
            show mother smile at right, speaking
            mother "Не просто. Из них получаются обереги. Моя бабушка говорила, что море в них оставляет свой шёпот."
            mother "Давай сделаем ожерелье. Такое же, как носила она."
            show mother smile at right, listening
            "Мать садится на пол, достаёт нитки и начинает нанизывать ракушки."

            menu:
                "Сесть рядом и помогать":
                    show miel happy at left, speaking
                    miel_char "А можно я выберу самую красивую?"
                    show miel happy at left, listening
                    show mother smile at right, speaking
                    mother "Конечно. Какую бы ты хотела?"
                    show mother smile at right, listening
                    "Ты выбираешь ракушку с розовым отливом. Мать вешает её на нить."
                    show miel happy at left, speaking
                    miel_char "Она как закат."
                    show miel happy at left, listening
                    mother "Так и назовём её — капелька заката."
                    $ relation_mother += 2
                "Просто наблюдать":
                    show miel happy at left, speaking
                    miel_char "Ты так ловко! А меня научишь?"
                    show miel happy at left, listening
                    show mother smile at right, speaking
                    mother "Когда-нибудь. А пока держи готовое ожерелье."
                    show mother smile at right, listening
            "Через некоторое время мать протягивает тебе ожерелье. Ракушки тихо позвякивают."
            mother "Носи. Оно будет напоминать тебе о море, даже когда ты уйдёшь далеко."
            "Ты вешаешь ожерелье на шею. Оно тёплое от маминых рук."
            $ talked_to_mother_shells_done = True
            $ island_quests_done += 1
            $ inventory_items.append("ожерелье из ракушек")
            hide mother smile
            hide miel
            jump island_actions

        # ------------------------------------------------------------
        #   ОТДАТЬ МАТЕРИ ЛУННЫЙ ЦВЕТОК
        # ------------------------------------------------------------
        "Отдать матери лунный цветок" if current_location == "hut" and q_moon_flower and not talked_to_mother_moon_flower_done:
            show miel happy at left, listening
            show mother smile at right, listening
            "Ты протягиваешь цветок. Его лепестки светятся в полумраке хижины."
            show mother smile at right, speaking
            mother "Миэль... Ты нашла лунный цветок? Я думала, они исчезли с нашего острова."
            show mother smile at right, listening
            show miel happy at left, speaking
            miel_char "Он рос в самой чаще! И так пах... вкусно."
            show miel happy at left, listening
            "Мать нежно берёт цветок и подносит к лицу."
            show mother smile at right, speaking
            mother "Говорят, если положить его под подушку, он покажет вещий сон. Я видела в детстве, как бабушка так делала."
            show mother smile at right, listening
            "Она смотрит на тебя с лукавой улыбкой."

            menu:
                "Попросить, чтобы она оставила цветок себе":
                    show miel thoughtful at left, speaking
                    miel_char "Пусть он тебе сон покажет. Вдруг ты увидишь что-то хорошее."
                    show miel thoughtful at left, listening
                    show mother smile at right, speaking
                    mother "Тогда я положу его под свою подушку. Спасибо, дочка."
                    show mother smile at right, listening
                    "Мать обнимает тебя, и ты чувствуешь запах лунного цветка на её шерсти."
                    $ relation_mother += 3
                "Спросить, можно ли оставить цветок себе":
                    show miel happy at left, speaking
                    miel_char "А можно я оставлю его? Мне кажется, он мне тоже приснится."
                    show miel happy at left, listening
                    show mother smile at right, speaking
                    mother "Конечно. Только не забудь поделиться, если увидишь что-то важное."
                    show mother smile at right, listening
                    "Мать кладёт цветок в маленькую шкатулку и протягивает тебе."
            "Ты убираешь цветок в сумку, чувствуя его мягкое тепло."
            $ talked_to_mother_moon_flower_done = True
            $ island_quests_done += 1
            hide mother smile
            hide miel
            jump island_actions

        # ------------------------------------------------------------
        #   ПОКАЗАТЬ РЫБУ МАМЕ
        # ------------------------------------------------------------
        "Показать рыбу маме" if current_location == "hut" and q_fish_for_family and not showed_fish_to_mother:
            show miel happy at left, listening
            show mother smile at right, listening
            "Ты вваливаешься в хижину, держа перед собой рыбу. Та блестит и пахнет морем."
            show mother smile at right, speaking
            mother "Ох! Неужели сама поймала?"
            show mother smile at right, listening
            show miel happy at left, speaking
            miel_char "Ага! Я стояла по колено в воде, а она как дёрнет! Я чуть не упала!"
            show miel happy at left, listening
            "Мать смеётся и вытирает руки о фартук."
            show mother smile at right, speaking
            mother "Это же настоящий великан! Такой рыбине хватит на целый пир."
            show mother smile at right, listening
            "Она подходит ближе и разглядывает улов."
            show mother smile at right, speaking
            mother "Знаешь, я приготовлю её по рецепту моей бабушки — с травами и лимонными листьями."
            show mother smile at right, listening

            menu:
                "Помочь готовить":
                    show miel happy at left, speaking
                    miel_char "Можно я помогу? Я уже умею чистить рыбу!"
                    show miel happy at left, listening
                    show mother smile at right, speaking
                    mother "Конечно, моя помощница. Но сначала сходи к отцу, расскажи ему."
                    mother "Пусть знает, какая у него дочь рыбачка."
                    show mother smile at right, listening
                    "Ты бежишь к двери, но мать добавляет:"
                    show mother smile at right, speaking
                    mother "И не забудь помыть руки!"
                    show mother smile at right, listening
                    show mother smile at right, speaking
                    mother "Я так рада, что ты хочешь учиться. Из тебя выйдет отличная хозяйка."
                    show mother smile at right, listening
                    $ relation_mother += 3
                "Спросить рецепт":
                    show miel happy at left, speaking
                    miel_char "А как ты её приготовишь? Расскажешь?"
                    show miel happy at left, listening
                    show mother smile at right, speaking
                    mother "Смотри: нужно взять свежие травы, лимонные листья и немного соли."
                    mother "Натираем рыбу, заворачиваем в пальмовый лист и на угли."
                    mother "Когда кожа зашкварчит — переворачивай. И не отходи, а то сгорит."
                    show mother smile at right, listening
                    "Ты слушаешь, запоминая каждое слово. Может, когда-нибудь повторишь."
                    $ relation_mother += 2
            "Ты оставляешь рыбу на столе и убегаешь, гордая собой."
            $ showed_fish_to_mother = True
            $ relation_mother += 5
            hide mother smile
            hide miel
            jump island_actions

        # ------------------------------------------------------------
        #   УГОСТИТЬ МАМУ ОРЕХАМИ
        # ------------------------------------------------------------
        "Угостить маму орехами" if current_location == "hut" and "орехи" in inventory_items and not gave_nuts_to_mother:
            show miel happy at left, listening
            show mother smile at right, listening
            "Ты достаёшь из мешочка горсть орехов и кладёшь на стол."
            show mother smile at right, speaking
            mother "Откуда такое богатство?"
            show mother smile at right, listening
            show miel happy at left, speaking
            miel_char "Это от кабана! Я принесла ему сладкий корень, а он дал орехи."
            show miel happy at left, listening
            "Мать берёт один орех, щурится."
            show mother smile at right, speaking
            mother "Ты умудрилась подружиться со старым ворчуном? Он же никого не любит."
            show mother smile at right, listening
            show miel happy at left, speaking
            miel_char "Он не такой уж и злой. Просто он одинокий."
            show miel happy at left, listening
            "Мать мягко улыбается и щёлкает орех."
            show mother smile at right, speaking
            mother "Ты умеешь видеть добро в других. Это редкий дар."
            show mother smile at right, listening
            "Она на мгновение замолкает, глядя на огонь."
            show mother smile at right, speaking
            mother "Знаешь, я тоже когда-то была одинокой. До того, как встретила твоего отца."
            show mother smile at right, listening

            menu:
                "Спросить, как она встретила отца":
                    show miel happy at left, speaking
                    miel_char "А как вы встретились? Расскажи!"
                    show miel happy at left, listening
                    show mother smile at right, speaking
                    mother "Он упал в воду, пытаясь поймать рыбу, а я смеялась."
                    mother "Он был мокрый, смущённый и такой смешной, что я влюбилась."
                    show mother smile at right, listening
                    "Ты хихикаешь, представляя папу мокрым."
                    $ relation_mother += 3
                "Просто съесть орехи вместе":
                    show miel happy at left, speaking
                    miel_char "Давай есть! А то уже щёлкать охота."
                    show miel happy at left, listening
                    "Мать улыбается, и вы сидите у огня, щёлкаете орехи и болтаете о пустяках."
                    $ relation_mother += 2
            $ gave_nuts_to_mother = True
            $ inventory_items.remove("орехи")
            $ relation_mother += 3
            hide mother smile
            hide miel
            jump island_actions

        # ------------------------------------------------------------
        #   ПОГОВОРИТЬ С КВЕ
        # ------------------------------------------------------------
        "Поговорить с Кве" if current_location == "village":
            call kve_talk
            jump island_actions

        # ------------------------------------------------------------
        #   ПОГОВОРИТЬ С КАБАНОМ
        # ------------------------------------------------------------
        "Поговорить с кабаном" if current_location == "village":
            call boar_talk
            jump island_actions

        # ------------------------------------------------------------
        #   ПОГОВОРИТЬ СО СКОРКОМ
        # ------------------------------------------------------------
        "Поговорить со Скорком" if current_location == "village":
            call skork_talk
            jump island_actions

        # ------------------------------------------------------------
        #   ПОПИТЬ ВОДЫ
        # ------------------------------------------------------------
        "Попить воды" if current_location == "waterfall":
            "Ты подходишь к водопаду. Прохладные брызги оседают на шерсти."
            "Ты чувствуешь, как усталость уходит. Вода хрустально-чистая, пахнет мокрыми камнями и свежестью."
            "Ты пьёшь — и кажется, что вместе с водой внутрь проникает сама жизнь этого места."
            show miel happy at left
            miel_char "Как вкусно! Самая лучшая вода на свете."
            hide miel
            jump island_actions

        # ------------------------------------------------------------
        #   ЗАЛЕЗТЬ НА СКАЛЫ
        # ------------------------------------------------------------
        "Залезть на скалы" if current_location == "cliffs":
            call explore_cliffs
            jump island_actions

        # ------------------------------------------------------------
        #   ПОЙМАТЬ КРАБОВ
        # ------------------------------------------------------------
        "Поискать крабов" if current_location == "mangroves" and not q_crabs:
            call find_crabs
            jump island_actions

        # ------------------------------------------------------------
        #   НАЛОВИТЬ РЫБЫ
        # ------------------------------------------------------------
        "Наловить рыбы" if current_location == "mangroves" and not q_fish_for_family:
            call fish_for_family
            jump island_actions

        # ------------------------------------------------------------
        #   НАЙТИ ЛЕКАРСТВЕННЫЕ ТРАВЫ
        # ------------------------------------------------------------
        "Найти лекарственные травы" if current_location == "jungle" and not q_herbs:
            call find_herbs
            jump island_actions

        # ------------------------------------------------------------
        #   НАЙТИ СЛАДКИЙ КОРЕНЬ
        # ------------------------------------------------------------
        "Найти сладкий корень" if current_location == "jungle" and not q_root and talked_to_boar:
            call find_root
            jump island_actions

        # ------------------------------------------------------------
        #   НАЙТИ ЛУННЫЙ ЦВЕТОК
        # ------------------------------------------------------------
        "Найти лунный цветок" if current_location == "jungle" and talked_to_mother_herbs and not q_moon_flower:
            call find_moon_flower
            jump island_actions

        # ------------------------------------------------------------
        #   ПОЧИНИТЬ КРЫШУ КВЕ
        # ------------------------------------------------------------
        "Починить крышу Кве (принести листья и лианы)" if current_location == "village" and q_repair_roof and not q_repair_roof_done:
            call repair_kve_roof
            jump island_actions

        # ------------------------------------------------------------
        #   ПОМОЧЬ СКОРКУ (ПРИНЕСТИ МАТЕРИАЛЫ)
        # ------------------------------------------------------------
        "Помочь Скорку (принести материалы)" if current_location == "ship_graveyard" and q_skork_boat and not talked_to_skork_done:
            call find_boat_materials
            jump island_actions

        # ------------------------------------------------------------
        #   ПОДНОШЕНИЕ К СВЯТИЛИЩУ
        # ------------------------------------------------------------
        "Принести подношение к святилищу" if current_location == "ancient_tree" and not q_shrine_offering:
            call shrine_offering
            jump island_actions

        # ------------------------------------------------------------
        #   ОЧИСТИТЬ ТОТЕМ
        # ------------------------------------------------------------
        "Очистить тотем" if current_location == "village" and not q_totem_clean:
            call clean_totem
            jump island_actions

        # ------------------------------------------------------------
        #   ИССЛЕДОВАТЬ ПЕЩЕРУ
        # ------------------------------------------------------------
        "Исследовать пещеру" if current_location == "cave" and not has_visited_cave:
            call explore_cave
            jump island_actions

        # ------------------------------------------------------------
        #   СДЕЛАТЬ ОТТИСК ДРЕВНЕЙ НАДПИСИ
        # ------------------------------------------------------------
        "Сделать оттиск древней надписи" if current_location == "cave" and has_paper_coal and q_ancient_script and not q_ancient_script_done:
            "Ты достаёшь бумагу и уголь. Прижимаешь лист к каменным письменам и аккуратно проводишь углём."
            "На бумаге проступают символы: волны, корабль с чёрным парусом, фигура кота."
            show miel thoughtful at left
            miel_char "Это похоже на карту... или предупреждение."
            hide miel
            $ q_ancient_script_done = True
            $ island_quests_done += 1
            $ inventory_items.remove("бумага и уголь")
            $ inventory_items.append("оттиск древней надписи")
            jump island_actions

        # ------------------------------------------------------------
        #   ИСКАТЬ СВЕТЯЩИЙСЯ МОХ
        # ------------------------------------------------------------
        "Искать светящийся мох" if current_location == "cave" and q_glowing_moss_asked and not q_glowing_moss:
            call find_glowing_moss
            jump island_actions

        # ------------------------------------------------------------
        #   ИССЛЕДОВАТЬ КОРАБЕЛЬНОЕ КЛАДБИЩЕ
        # ------------------------------------------------------------
        "Исследовать корабельное кладбище" if current_location == "ship_graveyard" and not has_visited_shipyard:
            call explore_shipyard
            jump island_actions

        # ------------------------------------------------------------
        #   ПЕРЕМЕЩЕНИЕ
        # ------------------------------------------------------------
        "Перейти в другую локацию":
            menu:
                "Куда ты хочешь пойти?"
                "🏖️ Пляж" if current_location != "beach":
                    jump beach
                "🏠 Хижина" if current_location != "hut":
                    jump hut
                "🌴 Джунгли" if current_location != "jungle":
                    jump jungle
                "🏘️ Деревня" if current_location != "village":
                    jump village
                "🕳️ Пещера" if current_location != "cave":
                    jump cave
                "💧 Водопад" if current_location != "waterfall":
                    jump waterfall
                "🌿 Мангры" if current_location != "mangroves":
                    jump mangroves
                "🪨 Скалы" if current_location != "cliffs":
                    jump cliffs
                "🌳 Древнее дерево" if current_location != "ancient_tree":
                    jump ancient_tree
                "⛵ Корабельное кладбище" if current_location != "ship_graveyard":
                    jump ship_graveyard

        # ------------------------------------------------------------
        #   ЗАВЕРШЕНИЕ ДНЯ (НАЧАТЬ СЮЖЕТ)
        # ------------------------------------------------------------
        "Закончить день (начать сюжет)":
            menu:
                "Ты чувствуешь, что скоро что-то произойдёт. Готова ли ты встретить рассвет?"
                "Да, я готова":
                    jump attack_scene
                "Нет, дай мне ещё немного времени":
                    jump island_actions

# ------------------------------------------------------------
#   ВСПОМОГАТЕЛЬНЫЕ ПРОЦЕДУРЫ ДЛЯ ДЕЙСТВИЙ
# ------------------------------------------------------------

# ------------------------------------------------------------
#   ОСМОТРЕТЬСЯ НА ПЛЯЖЕ
# ------------------------------------------------------------
label explore_beach:
    "Ты идёшь по влажному песку, оставляя следы, которые тут же смывает волна."
    "Море дышит — то набегает, то отступает, как огромный живой зверь."
    "Чайки кричат где-то в вышине, их голоса разносятся над водой."
    "Ты замечаешь ракушки, рассыпанные по песку — они блестят на солнце, будто осколки упавшей луны."
    "Старые сети, оставленные отцом, лежат тут же, и рыбак возится со своей лодкой неподалёку."
    if not q_shells:
        menu:
            "Среди ракушек есть особенно красивые — витые, с перламутром внутри. Матери бы они понравились. Собрать?"
            "Собрать ракушки":
                call collect_shells
            "Вернуться":
                "Ты решаешь пока не собирать их."
    else:
        "Ты уже собрала все красивые ракушки."
    if renpy.random.randint(1, 10) == 1:
        call event_beach_fish
    return

# ------------------------------------------------------------
#   ОСМОТРЕТЬСЯ НА СКАЛАХ
# ------------------------------------------------------------
label explore_cliffs:
    "Ты карабкаешься по крутому склону. Ветер становится сильнее, играет с твоей шерстью."
    "С каждым шагом открывается всё больше неба. Наконец ты на вершине."
    "Внизу — океан, бесконечный, до самого горизонта. Он переливается синим, зелёным, серебряным."
    "Где-то там, за горизонтом, другие земли — люди, города, чудеса."
    "А здесь, на скале, ты чувствуешь себя маленькой, но бесконечно свободной."
    if not has_visited_cliffs:
        $ has_visited_cliffs = True
        "Ты замечаешь что-то блестящее в трещине скалы."
        "Это монета — старая, с изображением морского змея. Она лежит тут уже много лет, дожидаясь, когда её найдут."
        call event_cliffs_coin
    else:
        "Ты уже была здесь. Но вид по-прежнему захватывает дух."
    return

# ------------------------------------------------------------
#   ИССЛЕДОВАТЬ ПЕЩЕРУ
# ------------------------------------------------------------
label explore_cave:
    $ has_visited_cave = True
    "Ты входишь в пещеру. Здесь холодно и сыро, капли воды падают где-то в глубине, создавая ритмичный звук."
    "Воздух пахнет влажным камнем и чем-то древним."
    "На стенах — рисунки, оставленные неизвестными художниками много веков назад. Корабли с высокими парусами, рыбы, звёзды, танцующие фигуры."
    "Ты проводишь пальцем по одной из линий — она шершавая, тёплая, будто хранит память рук, которые её создали."
    if not q_ancient_script:
        "Ты замечаешь необычную надпись в углу. Символы не похожи ни на один из известных тебе языков."
        "Чтобы расшифровать их, нужен уголь и бумага — сделать оттиск."
        $ q_ancient_script = True
    if renpy.random.randint(1, 8) == 1:
        call event_cave_collapse
    return

# ------------------------------------------------------------
#   ИССЛЕДОВАТЬ КОРАБЕЛЬНОЕ КЛАДБИЩЕ
# ------------------------------------------------------------
label explore_shipyard:
    $ has_visited_shipyard = True
    "Ты идёшь по южному берегу, где волны выбросили обломки старых кораблей."
    "Здесь пахнет смолой, гнилым деревом и железом."
    "Остовы судов торчат из песка, как скелеты древних морских чудовищ."
    "Ветер гуляет среди них, издавая низкий, печальный звук — будто корабли всё ещё помнят свои путешествия и оплакивают их."
    if not q_skork_boat:
        "Среди обломков можно найти крепкие доски и куски застывшей смолы — именно то, что нужно Скорку для лодки."
    return

# ------------------------------------------------------------
#   РЕАЛИЗАЦИЯ КВЕСТОВЫХ ДЕЙСТВИЙ
# ------------------------------------------------------------

# ------------------------------------------------------------
#   КВЕСТ: СОБРАТЬ РАКУШКИ
# ------------------------------------------------------------
label collect_shells:
    "Ты наклоняешься и начинаешь собирать ракушки."
    "Они разные — гладкие, витые, с узорами, похожими на звёзды."
    "Ты выбираешь самые красивые, чувствуя их прохладу в ладонях. Они пахнут морем и солью."
    show miel happy at left
    miel_char "Маме точно понравятся!"
    $ q_shells = True
    $ inventory_items.append("ракушки")
    hide miel
    return

# ------------------------------------------------------------
#   КВЕСТ: НАЙТИ ЛЕКАРСТВЕННЫЕ ТРАВЫ
# ------------------------------------------------------------
label find_herbs:
    "Ты идёшь вглубь джунглей, раздвигая ветви. Здесь сумрачно и влажно, воздух наполнен запахом зелени и влажной земли."
    "Среди пёстрых листьев ты узнаёшь те самые травы, которые показывала мать — их листья чуть шершавые и пахнут терпко и свежо."
    "Ты срываешь их аккуратно, с благодарностью."
    show miel thoughtful at left
    miel_char "Кажется, это зверобой. И чабрец. Мама говорила, они от лихорадки помогают."
    $ q_herbs = True
    $ inventory_items.append("лекарственные травы")
    hide miel
    return

# ------------------------------------------------------------
#   КВЕСТ: НАЙТИ СЛАДКИЙ КОРЕНЬ
# ------------------------------------------------------------
label find_root:
    "Ты вспоминаешь слова кабана и ищешь под старыми деревьями."
    "Наконец ты замечаешь его — толстый, сочный корень, выступающий из земли."
    "Ты поддеваешь его рукой, и он легко поддаётся. От него пахнет сладко, почти как мёд. Кабан будет доволен."
    show miel happy at left
    miel_char "Тяжёлый какой! Но кабан сказал, без него суп не суп."
    $ q_root = True
    $ inventory_items.append("сладкий корень")
    hide miel
    return

# ------------------------------------------------------------
#   КВЕСТ: ПОЙМАТЬ КРАБОВ
# ------------------------------------------------------------
label find_crabs:
    $ has_visited_mangroves = True
    "Ты осторожно запускаешь руки в мутную воду мангров. Вода прохладная, на дне — ил и корни."
    "Ты двигаешься медленно, ощущая каждый камешек. Внезапно — щипок!"
    "Ты выдёргиваешь руку, и на твоей ладони висит здоровенный краб, грозно щёлкающий клешнёй."
    "Ещё два прячутся в норах — но ты ловкая и быстрая. Улов хорош!"
    show miel happy at left
    miel_char "Ай! Щиплется! Но я всё равно тебя поймала."
    $ q_crabs = True
    $ inventory_items.append("крабы")
    hide miel
    return

# ------------------------------------------------------------
#   КВЕСТ: НАЛОВИТЬ РЫБЫ
# ------------------------------------------------------------
label fish_for_family:
    $ has_visited_mangroves = True
    "Ты стоишь по колено в воде, глядя на сверкающую гладь. Видишь тени — рыбы снуют между корнями."
    "Ты делаешь резкое движение, и через мгновение в твоих руках бьётся серебристое тело."
    "Ещё одна, и ещё... Рыба свежая и упругая. Вечером будет хороший ужин."
    show miel happy at left
    miel_char "Вот это улов! Папа удивится."
    $ q_fish_for_family = True
    $ island_quests_done += 1
    $ inventory_items.append("свежая рыба")
    hide miel
    return

# ------------------------------------------------------------
#   КВЕСТ: ПОЧИНИТЬ КРЫШУ КВЕ
# ------------------------------------------------------------
label repair_kve_roof:
    "Ты собираешь самые большие пальмовые листья и крепкие лианы."
    "Ты забираешься на крышу хижины Кве — она старая, местами прогнившая."
    "Ты работаешь, переплетая листья с лианами, чинишь прорехи."
    "Солнце припекает, руки устают, но когда ты спускаешься и видишь результат, чувствуешь гордость. Крыша больше не течёт."
    show miel happy at left
    miel_char "Теперь Кве не промокнет! Надо ей сказать."
    $ q_repair_roof_done = True
    hide miel
    return

# ------------------------------------------------------------
#   КВЕСТ: НАЙТИ МАТЕРИАЛЫ ДЛЯ ЛОДКИ СКОРКА
# ------------------------------------------------------------
label find_boat_materials:
    "Ты бродишь среди обломков, разглядывая почерневшие доски."
    "Одна из них выглядит крепкой — ты отдираешь её."
    "Рядом находишь кусок застывшей смолы, тёмный и липкий на вид. Всё это пригодится Скорку."
    show miel happy at left
    miel_char "Тяжёлые, но я справлюсь. Скорк будет рад."
    $ talked_to_skork_done = True
    $ inventory_items.append("доски и смола")
    hide miel
    return

# ------------------------------------------------------------
#   КВЕСТ: ПОДНОШЕНИЕ К СВЯТИЛИЩУ
# ------------------------------------------------------------
label shrine_offering:
    "Ты кладёшь на алтарь найденный цветок и гладкий камень."
    "Секунду ничего не происходит. Потом ты чувствуешь лёгкое дуновение — хотя ветра нет."
    "По телу пробегает тепло, и кажется, что древнее дерево вздыхает, принимая твой дар."
    show miel thoughtful at left
    miel_char "Кто-то здесь есть... или был. Как спокойно."
    $ q_shrine_offering = True
    $ island_quests_done += 1
    hide miel
    return

# ------------------------------------------------------------
#   КВЕСТ: ОЧИСТИТЬ ТОТЕМ
# ------------------------------------------------------------
label clean_totem:
    "Тотем стоит в центре деревни, мрачный и старый."
    "Ты берёшь скребок и начинаешь счищать лишайник с его каменной поверхности."
    "Под зелёным налётом проступают древние линии — фигуры зверей, звёзды, волны."
    "Когда ты заканчиваешь, тотем будто начинает сиять — от него исходит древняя, спокойная сила."
    show miel happy at left
    miel_char "Ожил... Теперь деревня под защитой."
    $ q_totem_clean = True
    $ island_quests_done += 1
    hide miel
    return

# ------------------------------------------------------------
#   КВЕСТ: НАЙТИ ЛУННЫЙ ЦВЕТОК
# ------------------------------------------------------------
label find_moon_flower:
    "Ты пробираешься в самую чащу джунглей, куда редко заглядывает солнце."
    "У корней древнего дерева, в пятне лунного света, распустился цветок с серебристыми лепестками."
    "Он пахнет ночной прохладой и едва уловимыми грёзами."
    show miel happy at left
    miel_char "Лунный цветок! Мама говорила, он помогает видеть вещие сны."
    $ q_moon_flower = True
    $ inventory_items.append("лунный цветок")
    hide miel
    return

# ------------------------------------------------------------
#   КВЕСТ: НАЙТИ СВЕТЯЩИЙСЯ МОХ
# ------------------------------------------------------------
label find_glowing_moss:
    "В сырой глубине пещеры ты замечаешь мягкое голубоватое свечение на камнях."
    "Это мох, который впитывает магию земли и светится в темноте."
    show miel happy at left
    miel_char "Как красиво... Кве такой точно пригодится для свитков!"
    $ q_glowing_moss = True
    $ inventory_items.append("светящийся мох")
    hide miel
    return