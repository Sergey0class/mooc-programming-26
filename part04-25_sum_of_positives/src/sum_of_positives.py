# Write your solution here


def sum_of_positives(list: list):

    my_list = []
    for i in range(0, len(list)):
        if list[i] > 0:
            my_list.append(list[i])
    return sum(my_list)
