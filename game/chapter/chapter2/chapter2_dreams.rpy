# chapter2_dreams.rpy
# Сны — короткие эмоциональные сцены. В них нет выбора локаций;
# каждый сон возвращает игрока в линейное прохождение.

label dream_one:
    scene bg_beach with fade
    "В первую ночь тебе снится остров."
    "Не сгоревший. Не пустой. Такой, каким он был раньше."
    show mother smile at left, listening
    show father smile at right, listening
    show miel happy at center, listening
    "Мама сидит у воды, отец чинит сеть. Они не замечают, что ты стоишь в нескольких шагах."
    show miel happy at center, speaking
    miel_char "Мама! Папа!"
    show miel happy at center, listening
    "Они оборачиваются. Мать раскрывает объятия. Отец улыбается."
    show mother smile at left, speaking
    mother "Иди сюда, моя маленькая."
    show mother smile at left, listening
    show father smile at right, speaking
    father "Мы здесь."
    show father smile at right, listening
    "Ты бежишь к ним. Но песок под ногами становится вязким, будто держит тебя."
    "Мать всё ещё улыбается, но её голос постепенно уносит ветер."
    "Ты просыпаешься с открытым ртом — ты звала их, но в трюме не издала ни звука."
    scene bg_hold with fade
    show miel sad at center, listening
    "Осколок ракушки впился в ладонь. Ты не разжимаешь пальцы."
    $ dream_one_done = True
    return


label dream_two:
    scene bg_deck with fade
    "На четвёртую ночь тебе снится палуба."
    "Чёрные паруса закрывают небо. Крюкастый идёт к тебе, но вместо лица у него пустая тень."
    show miel scared at center, listening
    show miel scared at center, speaking
    miel_char "Не подходи!"
    show miel scared at center, listening
    "Ты бежишь, но каждый шаг возвращает тебя к тому месту, где тебя схватили."
    "Вдалеке отец кричит:"
    show father serious at right, listening
    show father serious at right, speaking
    father "Живи, Миэль!"
    show father serious at right, listening
    "Ты хочешь ответить, но рот наполнен морской водой."
    scene bg_hold with fade
    "Ты просыпаешься, хватая воздух. Скорк сидит у прутьев и не спрашивает, что тебе приснилось."
    show skork at right, speaking
    skork "Я слышал. Побудь немного здесь. Я не сплю."
    show skork at right, listening
    $ dream_two_done = True
    return


label dream_three:
    scene bg_hold with fade
    "После осмотра хозяина тебе снится арена."
    "Песок под ногами горячий. Толпа ревёт, но ты не можешь различить ни одного лица."
    "Напротив стоит огромная собака. Она не рычит — только смотрит на тебя."
    show miel scared at center, listening
    show miel scared at center, speaking
    miel_char "Я не хочу быть здесь. Я не хочу, чтобы меня заставляли."
    show miel scared at center, listening
    "За решёткой ты видишь мать. Она не может войти. Отец держит её за плечи."
    "Ты просыпаешься прежде, чем открывается клетка арены."
    "Скорк сидит рядом."
    show skork at right, speaking
    skork "Это был сон. Пока ты здесь, я не дам им забрать тебя без борьбы."
    show skork at right, listening
    $ dream_three_done = True
    return


label dream_four:
    scene bg_night2 with fade
    "Тебе снится ночь нападения."
    "Крыши в огне. Мать держит тебя за руку. Отец стоит среди дыма."
    show mother worried at left, listening
    show father serious at right, listening
    show miel scared at center, listening
    show miel scared at center, speaking
    miel_char "Папа! Иди с нами!"
    show miel scared at center, listening
    show father serious at right, speaking
    father "Я рядом, Миэль. Даже если ты меня не видишь — живи."
    show father serious at right, listening
    "Ты пытаешься удержать его голос, но огонь становится громче."
    "Мать наклоняется к тебе и касается лбом твоего лба."
    show mother worried at left, speaking
    mother "Ты не виновата, маленькая. Слышишь? Не виновата."
    show mother worried at left, listening
    scene bg_hold with fade
    "Ты открываешь глаза и долго не можешь понять, где сон, а где трюм."
    "Шептунья сидит рядом. Она не задаёт вопросов, просто остаётся."
    $ dream_four_done = True
    return


label dream_five:
    scene bg_beach with fade
    "В последнюю ночь перед штормом тебе снится берег."
    "На этот раз родителей нет. Только море, тёплый ветер и следы маленьких лап на песке."
    show miel thoughtful at center, listening
    "Ты понимаешь, что следы ведут не к дому, а от него."
    "Ты хочешь развернуться, но слышишь мамину песню. Не слова — только мелодию, которую она напевала у очага."
    "Ты идёшь дальше, пока песня не становится частью шума волн."
    scene bg_hold with fade
    show miel sad at center, listening
    show miel sad at center, speaking
    miel_char "Я помню. Я всё помню."
    show miel sad at center, listening
    $ dream_five_done = True
    return
