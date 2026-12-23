# Write your solution here

def remove_smallest(numbers: list):
    min_numbers = numbers[0]

    for i in numbers:
        if min_numbers > i:
            min_numbers = i

    numbers.remove(min_numbers)
        
