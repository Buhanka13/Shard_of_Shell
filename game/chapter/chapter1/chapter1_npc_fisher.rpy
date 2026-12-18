# chapter1_npc_fisher.rpy

# ============================================================
#   ГЛАВА 1: ДИАЛОГИ С РЫБАКОМ
#   Дополнено: тема копчения, новые темы, анатомия
#   Эмоции Миэль приведены к доступным (happy, thoughtful, sad, angry, scared)
# ============================================================

# ------------------------------------------------------------
#   ДИАЛОГИ С РЫБАКОМ
# ------------------------------------------------------------
label fisher_talk:
    # ------------------------------------------------------------
    #   ПЕРВОЕ ЗНАКОМСТВО
    # ------------------------------------------------------------
    if not fisher_first_talk:
        show miel happy at left, listening
        show fisher at right, listening
        "Рыбак стоит на мелководье, чистя сеть. Вода плещется у его ног."
        "Его мокрые уши подрагивают, ловя шум прибоя."
        show fisher at right, speaking
        fisher "Привет, маленькая! Хороший денёк сегодня, правда?"
        fisher "Море тихое, солнце припекает. Хочешь помочь мне?"
        show fisher at right, listening
        show miel happy at left, speaking
        miel_char "А что нужно делать?"
        show miel happy at left, listening
        show fisher at right, speaking
        fisher "Я поймал пару рыбёшек, но для ужина мало. Может, наловишь крабов?"
        fisher "Я обменяю их на вяленую рыбу — лучшую на острове."
        show fisher at right, listening
        show miel happy at left, speaking
        miel_char "Крабов? Попробую! Где их искать?"
        show miel happy at left, listening
        fisher "В манграх, под корнями. Только осторожно — они щиплются."
        $ talked_to_fisher = True
        $ fisher_first_talk = True
        hide fisher
        hide miel
        return
    else:
        show miel happy at left, listening
        show fisher at right, speaking
        fisher "Снова пришла, рыбка? Что хочешь обсудить?"
        show fisher at right, listening

    # ------------------------------------------------------------
    #   ГЛАВНОЕ МЕНЮ РЫБАКА
    # ------------------------------------------------------------
    menu fisher_menu:
        "Что ты хочешь спросить или сделать?"

        # ------------------------------------------------------------
        #   КВЕСТ: ОТДАТЬ КРАБОВ
        # ------------------------------------------------------------
        "Отдать крабов" if q_crabs and not talked_to_fisher_done:
            show miel happy at left, speaking
            miel_char "Я поймала крабов! Они щипались, но я справилась."
            show miel happy at left, listening
            show fisher at right, speaking
            fisher "Ого, какие здоровые! Ты прирождённый рыбак!"
            "Он ловко подхватывает крабов, сверкнув когтями, и взамен даёт тебе вяленую рыбу."
            fisher "Держи. Я сам коптил. Если захочешь, могу научить тебя коптить."
            show fisher at right, listening
            show miel happy at left, speaking
            miel_char "Спасибо! Пахнет вкусно. Я принесу маме."
            show miel happy at left, listening
            $ talked_to_fisher_done = True
            $ island_quests_done += 1
            $ inventory_items.append("вяленая рыба")
            jump fisher_menu

        # ------------------------------------------------------------
        #   НАУЧИТЬ КОПТИТЬ РЫБУ
        # ------------------------------------------------------------
        "Научи коптить рыбу" if talked_to_fisher_done and not talked_to_fisher_smoking:
            show miel happy at left, speaking
            miel_char "Дядя рыбак, а как ты коптишь рыбу? Она такая вкусная!"
            show miel happy at left, listening
            show fisher at right, speaking
            fisher "Секрет прост: сначала соль, потом травы, а потом дым от сладких веток."
            fisher "Главное — не торопиться. Хорошая рыба любит терпение."
            show fisher at right, listening
            show miel thoughtful at left, speaking
            miel_char "А можно мне как-нибудь попробовать?"
            show miel thoughtful at left, listening
            fisher "Конечно. Приходи, когда поймаешь свою первую большую рыбу — вместе закоптим."
            $ talked_to_fisher_smoking = True
            $ relation_fisher += 3
            jump fisher_menu

        # ------------------------------------------------------------
        #   СОВЕТ О ЛОВЛЕ РЫБЫ
        # ------------------------------------------------------------
        "Как лучше ловить рыбу?" if not talked_to_fisher_advice:
            show miel happy at left, speaking
            miel_char "Дядя рыбак, а как ты узнаёшь, где рыба?"
            show miel happy at left, listening
            show fisher at right, speaking
            fisher "Рыба — это искусство. Она любит тихую воду, но не стоячую."
            fisher "Приходит на шум, но боится резких движений. Лучше всего ловить утром."
            "Он показывает рукой на мангры."
            fisher "Там — самое место. Сядь тихо, опусти ноги в воду и жди."
            fisher "Рыба сама придёт, если почувствует твоё спокойствие."
            show fisher at right, listening
            show miel thoughtful at left, speaking
            miel_char "Значит, нужно быть терпеливой... Как море."
            show miel thoughtful at left, listening
            $ talked_to_fisher_advice = True
            $ relation_fisher += 3
            jump fisher_menu

        # ------------------------------------------------------------
        #   РАССКАЗ О МОРЕ
        # ------------------------------------------------------------
        "Расскажи о море" if not talked_to_fisher_stories:
            show miel thoughtful at left, speaking
            miel_char "Ты много плавал. Море доброе или злое?"
            show miel thoughtful at left, listening
            show fisher at right, speaking
            fisher "Оно живое. Бывает спокойным, как зеркало, а бывает — как дикий зверь."
            "Он замолкает, глядя на волны."
            fisher "Оно забирает и дарит. Я потерял много друзей. Но оно же меня и кормит."
            fisher "Нужно уважать море. Не бояться, но и не быть наглым."
            show fisher at right, listening
            show miel thoughtful at left, speaking
            miel_char "Я запомню. Море как большой зверь, с которым нужно дружить."
            show miel thoughtful at left, listening
            fisher "Верно, маленькая. Дружба с морем — на всю жизнь."
            $ talked_to_fisher_stories = True
            $ relation_fisher += 4
            jump fisher_menu

        # ------------------------------------------------------------
        #   ГЛУПЫЙ ВОПРОС
        # ------------------------------------------------------------
        "Задать глупый вопрос" if not asked_funny_question:
            show miel happy at left, speaking
            miel_char "Дядя рыбак, а почему у рыб нет лап? Им же, наверное, скучно просто плавать."
            show miel happy at left, listening
            show fisher at right, speaking
            fisher "Ха-ха-ха! Вот умора! Лапы рыбе? Она бы тогда по берегу бегала и в деревню заходила в гости!"
            "Рыбак смеётся, вытирая слёзы."
            fisher "Нет, маленькая, рыбам лапы не нужны. Они и так счастливы в воде."
            show fisher at right, listening
            show miel happy at left, speaking
            miel_char "Жалко. Я бы хотела увидеть рыбу с лапками."
            show miel happy at left, listening
            fisher "Тогда это была бы уже не рыба, а чудо-юдо. Ладно, иди, насмешила старика."
            show miel happy at left, speaking
            miel_char "Я ещё приду, дядя рыбак! У меня много вопросов."
            show miel happy at left, listening
            fisher "Хе-хе, жду. Только не про рыбьи лапы!"
            $ asked_funny_question = True
            $ relation_fisher += 5
            jump fisher_menu

        # ------------------------------------------------------------
        #   РАССКАЗ О СЕМЬЕ РЫБАКА
        # ------------------------------------------------------------
        "Расскажи о своей семье" if not talked_to_fisher_family:
            show miel happy at left, speaking
            miel_char "Дядя рыбак, а у тебя есть семья? Дети?"
            show miel happy at left, listening
            show fisher at right, speaking
            fisher "Была жена, да померла от лихорадки. Детей не было."
            "Он вздыхает, но улыбается."
            fisher "Море — моя семья. Оно и кормит, и учит."
            show miel sad at left, speaking
            miel_char "Мне жаль... Но теперь у тебя есть я. Я буду приходить."
            show miel sad at left, listening
            fisher "Приходи, маленькая. Со мной веселее."
            $ talked_to_fisher_family = True
            $ relation_fisher += 4
            jump fisher_menu

        # ------------------------------------------------------------
        #   РАССКАЗ О ПИРАТАХ
        # ------------------------------------------------------------
        "Что ты знаешь о пиратах?" if not talked_to_fisher_pirates:
            show miel thoughtful at left, speaking
            miel_char "Дядя рыбак, а пираты когда-нибудь приплывали к нашему острову?"
            show miel thoughtful at left, listening
            show fisher at right, speaking
            fisher "Давно, ещё до твоего рождения. Они искали сокровища."
            "Он хмурится."
            fisher "Но старейшины тогда отстояли остров. Говорят, помогли духи."
            show miel happy at left, speaking
            miel_char "Духи? Наши духи-хранители?"
            show miel happy at left, listening
            fisher "Может, и так. А может, просто повезло."
            $ talked_to_fisher_pirates = True
            $ relation_fisher += 3
            jump fisher_menu

        # ------------------------------------------------------------
        #   ЗАВЕРШЕНИЕ РАЗГОВОРА
        # ------------------------------------------------------------
        "Закончить разговор":
            show miel happy at left, speaking
            miel_char "Спасибо, дядя рыбак. Я ещё приду."
            show miel happy at left, listening
            fisher "Приходи, маленькая. Море всегда ждёт таких, как ты."
            show miel happy at left, speaking
            miel_char "Обещаю!"
            show miel happy at left, listening
            "Рыбак машет тебе рукой и возвращается к сети."
            hide fisher
            hide miel
            return