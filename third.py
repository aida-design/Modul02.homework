def process_numbers(numbers):
    if not numbers:
        return

    for number in numbers:
        if number > 0:
            print(number)
process_numbers([1, -2, 3, 0, 5])
