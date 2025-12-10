def convert_to_numerals(number):

    # values = [
    #     (1, "I"),
    #     (5, "V"),
    #     (10, "X"),
    #     (50, "L"),
    #     (100, "C")
    #     (500, "D")
    #     (1000, "M"),
    # ]

    # ones = 0
    # tens = 0

    if number == 0:
        return "Invalid operation"
    return calculate_horizontal_addition(number)

    


def calculate_horizontal_addition(number):
    return 'I' * number

