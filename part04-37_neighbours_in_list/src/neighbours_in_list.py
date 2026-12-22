# Write your solution here


def longest_series_of_neighbours(number: list) -> int:

    old = 1
    maxi = 1
    res1 = 1
    res2 = -1
    lens = len(number)

    for i in range(0, lens - 1):
        result = number[i] - number[i + 1]

        if result == res1 or result == res2:
            maxi += 1
        else:
            maxi = 1

        if maxi > old:
            old = maxi

    return old
