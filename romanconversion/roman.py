def integer_to_roman(number):
    if not 1 <= number <= 3999:
        raise ValueError("Number must be between 1 and 3999.")

    symbols = [
        (1000, "M"), (900, "CM"), (500, "D"),
        (400, "CD"), (100, "C"), (90, "XC"),
        (50, "L"), (40, "XL"), (10, "X"),
        (9, "IX"), (5, "V"), (4, "IV"), (1, "I")
    ]

    result = ""

    for value, symbol in symbols:
        while number >= value:
            result += symbol
            number -= value

    return result


def roman_to_integer(roman):
    values = {
        "I": 1, "V": 5, "X": 10,
        "L": 50, "C": 100, "D": 500, "M": 1000
    }

    roman = roman.upper()

    if not roman:
        raise ValueError("Roman numeral cannot be empty.")

    if any(char not in values for char in roman):
        raise ValueError("Invalid Roman numeral character.")

    total = 0

    for i in range(len(roman)):
        current = values[roman[i]]

        if i + 1 < len(roman) and current < values[roman[i + 1]]:
            total -= current
        else:
            total += current

    if total < 1 or total > 3999:
        raise ValueError("Number must be between 1 and 3999.")

    if integer_to_roman(total) != roman:
        raise ValueError("Invalid Roman numeral format.")

    return total


if __name__ == "__main__":
    while True:
        try:
            text = input("Enter a Roman numeral: ")
            print("Integer:", roman_to_integer(text))
        except ValueError as error:
            print("Error:", error)

        again = input("Continue? (yes/no): ").lower()

        if again not in ("yes", "y"):
            print("Goodbye!")
            break
