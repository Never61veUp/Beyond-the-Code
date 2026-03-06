# script.rpy

label start:
    define config.default_music_volume = .15
    define config.default_sfx_volume = .15
    define config.default_voice_volume = .15
    jump scene_prologue


label choose_track:

    $ choice = renpy.display_menu([
        ("Веб-разработка", "web"),
        ("Мобильная разработка", "mobile"),
        ("Игры", "games"),
        ("Анализ данных", "data"),
    ])

    $ track = choice

    if track == "web":
        jump branch_web
    elif track == "mobile":
        jump branch_mobile
    elif track == "games":
        jump branch_games
    else:
        jump branch_data

label after_branch:
    $ current = renpy.store.__dict__.get("current_track", None)

    if current and not second_track_used:
        $ action = renpy.display_menu([
            ("Посмотреть другой трек", "second"),
            ("Перейти к итогам", "final"),
        ])

        if action == "second":
            $ second_track_used = True
            jump choose_second_track

    if current == "web":
        $ track = "web"
    elif current == "mobile":
        $ track = "mobile"
    elif current == "games":
        $ track = "games"
    elif current == "data":
        $ track = "data"

    jump final_scene


label choose_second_track:
    $ current = renpy.store.__dict__.get("current_track", None)
    $ options = []

    if current != "web":
        $ options.append(("Веб-разработка", "web"))
    if current != "mobile":
        $ options.append(("Мобильная разработка", "mobile"))
    if current != "games":
        $ options.append(("Игры", "games"))
    if current != "data":
        $ options.append(("Анализ данных", "data"))

    $ choice = renpy.display_menu(options)
    $ track = choice

    if track == "web":
        jump branch_web
    elif track == "mobile":
        jump branch_mobile
    elif track == "games":
        jump branch_games
    else:
        jump branch_data
