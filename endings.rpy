# endings.rpy

label after_branch:

    mira "Хочешь посмотреть второй трек, чтобы сравнить?"

    if second_track_used:
        jump ending_result

    $ choice = renpy.display_menu([
        ("Да, хочу второй трек.", "yes"),
        ("Нет, достаточно. Пойдём к финалу.", "no"),
    ])

    if choice == "yes":
        $ second_track_used = True
        $ score_curiosity += 1
        $ stress += 1
        jump choose_track
    else:
        jump ending_result


label ending_result:

    scene black
    with fade

    n "Итоги дня."

    if score_logic >= 2 and score_curiosity >= 2 and stress <= 2:
        n "Финал: Осознанный старт."
        n "Ты не знаешь всего, но умеешь учиться и задавать вопросы."
    elif stress >= 4:
        n "Финал: Пока не сейчас."
        n "Сейчас слишком тревожно. Начни с малого и вернись к выбору позже."
    else:
        n "Финал: Нужно попробовать."
        n "Сделай маленький проект за 14 дней и проверь интерес."

    n "Конец демо."
    return