import unittest

class TestRomanNumerals(unittest.TestCase):

    def test_converts_one(self):
        self.assertEqual(convert_to_numerals(1), 'I')

################################################

def convert_to_numerals(number):
    pass

if __name__ == '__main__':
    unittest.main()