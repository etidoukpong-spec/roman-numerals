import pytest
from roman_numerals import *

def test_converts_zero():
    assert  convert_to_numerals(0) == "Invalid operation"

# Validate the correct number is returned from passing in a single digit number - For example 9

# Validate the correct number is returned from passing in a two digit number - For example, 11/12


# Validate the pattern of numbers added together including other numbers that follow the same pattern e.g. 52
# Includes horizontal (e.g. 1-3) and vertical (e.g. 11, 21, 31)
def test_horizontal_digit_pattern():
        assert convert_to_numerals(3) == "III"
        assert convert_to_numerals(2) == "II"
        assert convert_to_numerals(1) == 'I'

# def test_vertical_digit_pattern():
#         assert convert_to_numerals(30) == "XXX"
#         assert convert_to_numerals(20) == "XX"
#         assert convert_to_numerals(10) == 'X'
    

# Validate the one before pattern for 4 and 9 including other numbers that follow the same pattern e.g. 44; 19
# 4, 9, 40 and 90, 400, 900, are subtractive pairs

# Validate that the correct symbol is mapped to a number
# 1 = I, 5 = V, 

# Testing to see if roman numeral conversion is performed in the correct way
    # def test_converts_one():
    #     .assert convert_to_numerals(1), 'I')

# Edge cases so what happens if the user were to input 0?