import unittest

class TestRomanNumerals(unittest.TestCase):

    def test_converts_one(self):
        self.assertEqual(convert_to_numerals(1), 'I')

################################################

def convert_to_numerals(number):
    pass

if __name__ == '__main__':
    unittest.main()

    # def test_converts_base_five(self):
    #     self.assertEqual(convert_to_numerals(5), 'V')
    
    # def test_converts_base_ten(self):
    #     self.assertEqual(convert_to_numerals(10), 'X')

    # def test_converts_base_fifty(self):
    #     self.assertEqual(convert_to_numerals(50), 'L')

    # def test_converts_base_one_hundred(self):
    #     self.assertEqual(convert_to_numerals(100), 'C')

    # def test_converts_base_five_hundred(self):
    #     self.assertEqual(convert_to_numerals(500), 'D')

    # def test_converts_base_one_thousand(self):
    #     self.assertEqual(convert_to_numerals(1000), 'M') 