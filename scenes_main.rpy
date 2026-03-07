# scenes_main.rpy

label scene_prologue:

    scene bg entrance at bg_full
    with fade

    n "Перед тобой здание университета. В руках - буклет, в голове - вопросы."
    you "Сейчас зайду - и либо вдохну полной грудью, либо захочу сбежать."

    play sound audio.sfx_phone
    show phone at phone
    with dissolve
    n "Телефон вибрирует."
    par "Ну что, ты уже там? Спроси всё, что нужно. И подумай головой."

    hide phone
    with dissolve
    $ choice = renpy.display_menu([
        ("Мне правда интересно программирование.", "interest"),
        ("Говорят, в IT хорошие перспективы.", "money"),
        ("Меня сюда почти отправили...", "parents"),
    ])

    if choice == "interest":
        $ motivation = "interest"
        $ score_curiosity += 1
    elif choice == "money":
        $ motivation = "money"
    else:
        $ motivation = "parents"
        $ stress += 1

    you "Я зайду. Посмотрю. Потом расскажу."

    if motivation == "parents":
        you "Если скажу правду - будет спор. Если совру - буду жить не свою жизнь."

    jump scene_hall


label scene_hall:

    scene bg hall at bg_full
    with fade

    show mira smile at center

    n "Холл гудит как улей: абитуриенты, родители, стенды и баннеры."
    n "К тебе подходит студентка."
    show mira smile

    mira "Привет! Ты на разработку- Я Мира, третий курс. Хочешь экскурсию «как оно на самом деле»?"

    $ choice = renpy.display_menu([
        ("Да, пожалуйста. Я немного потерялся(ась).", 1),
        ("Если честно... я сомневаюсь.", 2),
    ])

    if choice == 1:
        $ score_curiosity += 1
        mira "Отлично! Тогда начнём с лаборатории. Там самое понятное."
    else:
        $ stress += 1
        mira "Сомневаться - нормально. Давай просто посмотрим, без обещаний."

    $ choice = renpy.display_menu([
        ("Я буду задавать вопросы. Даже если неловко.", 1),
        ("Мне всё ещё неловко спрашивать...", 2),
    ])

    if choice == 1:
        $ score_curiosity += 1
        mira "Вот это правильная установка."
    else:
        $ stress += 1
        mira "Ничего. Начнём с простого. Я рядом."
        
    hide mira
    jump scene_lecture


label scene_lecture:

    scene bg lecture  at bg_full
    with fade

    show teach neutral at center
    n "Вы заходите в аудиторию. На экране слайд: «Разработка ПО = задачи + команда + пользователь»."

    teach "Коротко: разработка - это процесс. Уточнить. Разбить. Сделать. Проверить. Исправить."
    teach "Нужно уметь думать и не бояться ошибок."

    mira "Запомни: уточнять - это сила."

    $ choice = renpy.display_menu([
        ("Сразу пишу код.", 1),
        ("Уточняю требования и ограничения.", 2),
        ("Смотрю примеры и документацию.", 3),
    ])

    if choice == 1:
        $ stress += 1
        teach "Так делают все… один раз. Потом понимают, почему это больно."
    elif choice == 2:
        $ score_logic += 1
        teach "Верно. Один хороший вопрос экономит часы работы."
    else:
        $ score_curiosity += 1
        teach "Отлично. Умение искать - часть профессии."

    hide teach
    jump scene_lab


label scene_lab:
    scene bg lab  at bg_full
    with fade

    show mira neutral at left
    show kir neutral at right_zoom

    n "Компьютерная лаборатория. На экране - простые схемы и кусочки кода."
    mira "Смотри: это как рецепт. Перепутал шаги - результат непредсказуем."

    kir "Привет! Я Кирилл, выпускник. В работе сложнее всего - коммуникация и ответственность."

    $ choice = renpy.display_menu([
        ("Мне нравится общаться.", 1),
        ("Я тихий(ая), но работать могу.", 2),
        ("Хочу работать один и ни с кем не говорить.", 3),
    ])

    if choice == 1:
        $ score_team += 1
        kir "Тогда тебе будет проще расти. Но даже интровертам норм - навыки тренируются."
    elif choice == 2:
        $ score_team += 1
        kir "Это честно. В команде ценят не громкость, а ясность."
    else:
        $ stress += 1
        kir "Даже если ты один - ты общаешься с заказчиком и с будущим собой."

    mira "Теперь самое интересное: выбирай трек."

    jump choose_track
