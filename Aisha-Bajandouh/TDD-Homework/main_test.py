import unittest
from main import fizzbuzz, is_prime, are_anagrams,convert_temperature,is_valid_password, is_palindrome

class TestFizzBuzz(unittest.TestCase):
    def test_fizzbuzz(self):
        self.assertEqual(fizzbuzz(3), "Fizz")
        self.assertEqual(fizzbuzz(5), "Buzz")
        self.assertEqual(fizzbuzz(15), "FizzBuzz")
        self.assertEqual(fizzbuzz(0), "0")
        self.assertEqual(fizzbuzz(-1), "0")
        
class PrimeNum(unittest.TestCase):
   def test_prime(self):
      self.assertEqual(is_prime(547), True)
      self.assertEqual(is_prime(0), False)
      self.assertEqual(is_prime(1), False)
      self.assertEqual(is_prime(4), False)
      self.assertEqual(is_prime(2), True)
      self.assertEqual(is_prime(-2), False)
   
class AnagramCheker(unittest.TestCase):
   def test_anagram(self):
      self.assertEqual(are_anagrams("cat", "act"), True) 
      self.assertEqual(are_anagrams("c at", "ac t"), True) 
      self.assertEqual(are_anagrams("c At", "aC t"), True) 
      self.assertEqual(are_anagrams("c@at", "ac /t"), True) 
      self.assertEqual(are_anagrams("by_e", "bu y"), False) 

class TemperatureConverter(unittest.TestCase):
   def test_temorature(self):
      self.assertEqual(convert_temperature(40, "C"), 104 ) 
      self.assertEqual(convert_temperature(104, "F"), 40) 
      self.assertEqual(convert_temperature("104", "F"), "value type is wrong") 
      self.assertEqual(convert_temperature(104, "b"), "unit is wrong ") 
      self.assertEqual(convert_temperature(-273.16, "C"), "temperature is under the coldest poit ")
      self.assertEqual(convert_temperature(-459.68, "F"), "temperature is under the coldest poit ")

class PasswordValidator(unittest.TestCase):
   def test_password(self):
      self.assertEqual(is_valid_password("Aa123456"),True ) 
      self.assertEqual(is_valid_password("A1234567"), False) 
      self.assertEqual(is_valid_password("12345678"), False) 
      self.assertEqual(is_valid_password("A1234567890"), False) 
      self.assertEqual(is_valid_password("A@123456"), False) 
      self.assertEqual(is_valid_password("A#123456"), False) 

class IsPalindrome(unittest.TestCase):
   def test_Palindrome(self):
      self.assertEqual(is_palindrome(""),False ) 
      self.assertEqual(is_palindrome("HeLLo"),False ) 
      self.assertEqual(is_palindrome("HeL_@"),False ) 
      self.assertEqual(is_palindrome("hello"),False ) 
      self.assertEqual(is_palindrome("racecar"),True ) 

      



if __name__ == '__main__':
  unittest.main(verbosity=2 )