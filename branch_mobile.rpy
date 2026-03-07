label branch_mobile:
    $ current_track = "mobile"

    stop music fadeout 1.0
    scene bg mobile_lab  at bg_full
    with fade

    play music audio.music_mobile fadein 1.0

    show mira neutral at left
    show lina neutral at right

    n "Трек: Мобильная разработка."

    mira "Мобильные приложения - это то, что у людей всегда под рукой."
    lina "А значит - ограничения: экран маленький, интернет нестабильный, внимание короткое."


    # Мини-задание 1


    n "Мини-задание: сделать регистрацию простой, но безопасной."

    $ choice = renpy.display_menu([
        ("Только пароль, без подтверждения.", "weak"),
        ("Пароль + подтверждение кодом/почтой.", "secure"),
        ("Демо-режим без регистрации.", "demo"),
    ])

    if choice == "secure":
        $ score_logic += 1
        show mira smile at left
        lina "Отличный баланс безопасности и удобства."
        mira "Главное - не перегружать человека формами."
    elif choice == "demo":
        $ score_curiosity += 1
        lina "Иногда демо-режим повышает вовлечённость."
        mira "Но если есть личные данные - без регистрации не обойтись."
    else:
        $ stress += 1
        show mira support at left
        lina "Слишком просто - значит небезопасно."
        mira "А безопасность в мобайле критична."


    # Акцент: UI или логика

    show mira neutral at left

    lina "Что тебе интереснее в мобильной разработке?"

    $ choice = renpy.display_menu([
        ("Делать удобные экраны и анимации.", "ui"),
        ("Работать с логикой, API и данными.", "logic"),
        ("Хочу попробовать всё.", "both"),
    ])

    if choice == "ui":
        $ mobile_focus = "ui"
        $ score_curiosity += 1
        lina "Тогда тебе подойдёт работа с интерфейсами и UX."
        mira "Мобильный UX - отдельная наука."
    elif choice == "logic":
        $ mobile_focus = "logic"
        $ score_logic += 1
        lina "Тут пригодятся сети, кеширование, базы данных."
        mira "И продумывание крайних случаев."
    else:
        $ mobile_focus = None
        $ score_curiosity += 1
        lina "Отличный подход - сначала попробовать."

    # Ситуация со сроками

    play sound "audio/sfx/notify.wav"

    n "Телефон вибрирует. Сообщение от заказчика:"
    n "«СРОЧНО! Нужно сделать.. Срок - две недели.»"

    lina "Твоя реакция?"

    $ choice = renpy.display_menu([
        ("Соглашусь на всё и буду работать без сна.", "burnout"),
        ("Предложу MVP: главное сейчас, остальное позже.", "mvp"),
        ("Скажу, что невозможно, и откажусь.", "no"),
    ])

    if choice == "mvp":
        $ score_logic += 1
        $ score_team += 1
        show mira smile at left
        lina "Профессиональный подход."
        mira "MVP спасает проекты и нервы."
    elif choice == "burnout":
        $ stress += 2
        show mira support at left
        lina "Так часто выгорают."
        mira "Работа - марафон, не спринт."
    else:
        $ stress += 1
        lina "Иногда отказ - нормально. Но лучше сначала обсудить детали."
        mira "Коммуникация решает больше, чем кажется."

    # Мини-итог

    n "Итог MOBILE-трека:"

    if mobile_focus == "ui":
        n "Тебя тянет к интерфейсам и удобству."
    elif mobile_focus == "logic":
        n "Тебя тянет к логике и устойчивости приложений."
    else:
        n "Ты пока в поиске - это нормально."

    if stress >= 2:
        n "Подсказка: планирование и MVP помогают снизить давление."
    if score_team >= 1:
        n "Ты умеешь договариваться - это сильный навык."

    mira "Теперь ты увидел(а), что мобайл - это баланс удобства и инженерии."
    lina "Хочешь сравнить с другим треком?"

    hide mira
    hide lina

    jump after_branch
