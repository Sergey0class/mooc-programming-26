# Write your solution here


def who_won(game_board: list) -> int:

    player1 = 0
    player2 = 0

    for i in game_board:
        player1 += i.count(1)
        player2 += i.count(2)

    if player1 > player2:
        return 1
    elif player1 < player2:
        return 2
    else:
        return 0
