import pytest
from roman_numerals import *

def test_converts_zero():
    assert convert_to_numerals(0) == "Invalid operation"