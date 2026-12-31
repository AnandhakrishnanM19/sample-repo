def calculate_average(numbers):

    if not numbers:
        return 0

    return sum(numbers) / len(numbers)


def find_highest(numbers):
    return max(numbers)


def find_lowest(numbers):
    return min(numbers)