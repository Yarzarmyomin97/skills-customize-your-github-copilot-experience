def calculate_average(numbers):
    """Return the average of a list of numbers."""
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)


def find_max_value(numbers):
    """Return the maximum number in a list."""
    max_value = 0
    for number in numbers:
        if number > max_value:
            max_value = number
    return max_value


def safe_divide(a, b):
    """Divide a by b and return the result, or None for invalid division."""
    if b == 0:
        return None
    return a / b


def is_palindrome(text):
    """Check whether a text string is a palindrome."""
    cleaned = "".join(char.lower() for char in text if char.isalnum())
    return cleaned == cleaned[::-1]


if __name__ == "__main__":
    sample_numbers = [10, -5, 20]
    print("Average:", calculate_average(sample_numbers))
    print("Max value:", find_max_value(sample_numbers))
    print("Divide 10 by 2:", safe_divide(10, 2))
    print("Is 'Racecar' a palindrome?", is_palindrome("Racecar"))
