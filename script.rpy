# script.rpy

label start:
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