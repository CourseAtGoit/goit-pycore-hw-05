import re

def generator_numbers(text):
    # Find numbers that are separated by whitespace (or string boundaries).
    pattern = r'(?<!\S)\d+(?:\.\d+)?(?!\S)'
    numbers = re.findall(pattern, text)

    # Convert the found numbers from strings to floats and yield them one by one.
    for number in numbers:
        yield float(number.strip())