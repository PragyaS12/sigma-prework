def find_low_high(numbers):
    low = numbers[0]
    high = numbers[0]

    for n in numbers:
        if n < low:
            low = n
        if n > high:
            high = n

    return [low, high]


print(find_low_high([2, 4, 1, 0, 2, -1]))
