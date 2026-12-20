import unittest
from solution import *

class Checks(unittest.TestCase):
    def test_strings(self):
            self.assertEqual(greeting('Алексей'), 'Hello Алексей')
            self.assertEqual(product(2,3,' яблоки'), '6 яблоки')
            self.assertFalse(any(map(keyword.iskeyword, ('str','input','int','print'))))
    def test_power(self):
            for n in range(-4,5):
                for m in range(-5,6):
                    if n or m>=0: self.assertEqual(power(n,m), n**m)
    def test_invalid(self):
            self.assertRaises(ZeroDivisionError,power,0,-1)
            self.assertRaises(TypeError,power,1,1.5)

if __name__ == "__main__":
    unittest.main()
