def calculate_average(numbers):

    if not numbers:
        return 0

    return sum(numbers) / len(numbers)


def find_highest(numbers):
    return max(numbers)


def find_lowest(numbers):
    return min(numbers)

def power(a, b):
    return a ** b


def modulus(a, b):
    return a % b


def factorial(n):
    if n < 0:
        return "Invalid input"

    result = 1
    for i in range(1, n + 1):
        result *= i

    return result