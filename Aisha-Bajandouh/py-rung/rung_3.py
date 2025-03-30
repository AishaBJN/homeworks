# # Python Ladder Challenge - Notebook 3
# 
# _Author:_ Tim Book

# # Climb the Ladder!
# Our class moves quickly! Sometimes, it feels like we make leaps in logic that are a bit too big. Learn Python _slowly_, by doing many, many examples. Problems in this notebook start out easy and progressively get harder, so that the next rung of the Python ladder is always within reach.

# # Section VII: Functions
# In this section, every question gives example(s). You can (but don't need to) name your function accordingly. You _should_ test out the example to make sure your function works properly. If the example doesn't work, your answer is likely incorrect.

# 72) Write a function to compute the area of a triangle. You only need the base and height of a triangle to compute its area.
# 
# * _Example:_ `area_triangle(5, 4) == 10.0`
#ref(https://www.w3resource.com/python-exercises/python-basic-exercise-30.php)

def area_triangle(base, height ):
    return base * height / 2
print(area_triangle(5, 4))

# 73) Import `pi` from `math` and write a function to compute the area of a circle. You only need the radius of a circle to compute its area.
# 
# * _Example:_ `area_circle(10) == 314.159...`
def area_circle(r):
  import math
  return  math.pi * (r**2)
print(area_circle(10))

# 74) Write a function that takes in a number `max_num` and returns the sum of the numbers 1 through `max_num` (inclusive).
# * _Example:_ `sum_n(5) == 1 + 2 + 3 + 4 + 5 == 15`
def sum_n(max_num):
 sum = 0
 x = 1
 for x in range(1 + max_num):
     if x <= max_num:
         sum += x
         x += 1
 return sum
print(sum_n(5))
# 75) Write a function that takes in a number `max_num` and returns the sum of the square of the numbers 1 through `max_num` (inclusive).
# * `sum_squares(5) == 1 + 4 + 9 + 16 + 25 == 55`

def sum_squares(max_num):
 
 sum = 0
 for x in range(1, 1 + max_num):
    sum =sum +  x ** 2
 return sum
print(sum_squares(5))

# 76) Write a function that takes a number (an amount in euros) and convert it to U.S. dollars. There are 1.1 U.S. dollars per euro.
# * `to_dollar(10) == 11.0`
def to_dollar(euruos):
  convert_us = 1.1
  dollar = euruos * convert_us
  return dollar
print(to_dollar(10))
   

# 76) Write a function that takes a list of numbers (amounts in euros), and returns them converted to dollars. Use your answer to the previous question in your answer to this question.
# * _Example:_ `to_dollar_list([1, 10, 100]) == [1.1, 11.0, 110.0]`
# * _Note:_ You may get some decimal weirdness here.
def to_dollar_list(list_num):
   dollar = []
   for i in list_num:
      dollar.append(i * 1.1)
   return dollar
print(to_dollar_list([1, 10, 100]))

# 77) Write a function that takes a number (a person's height) and returns "Tall enough" if they are at least 5 feet (60 inches) or "Too short" if they are below 5 feet.
# * _Example:_ `is_tall(72) == 'Tall enough'`
# * _Example:_ `is_tall(52) == 'Too short'`
def is_tall(tall):
   if tall >= 60:
      return("Tall enough")
   elif tall < 60:
      return "Too short"
print(is_tall(72)) 
print(is_tall(52))   




# 78) Write a function that takes a list of numbers (peoples' heights) and returns a list of strings "Tall enough" or "Too short" as in the previous problem. Use your answer to the previous problem to help answer this problem.
# * _Example:_ `is_tall_list([58, 70, 60]) == ['Too short', 'Tall enough', 'Tall enough']`
def is_tall_list(tall):
   talls = []
   for i in tall:
     if i >= 60:
      talls.append("Tall enough")
     elif i < 60:
      talls.append("Too short"  ) 
   
   return talls
print(is_tall_list([58, 70, 60])) 

# 79) Write a function that takes in a numeric grade (0 to 100) and returns the letter grade (no pluses or minuses). In a traditional rubric, that would be as follows:
# 
# * 90 or above = A
# * 80 - 89 = B
# * 70 - 79 = C
# * 60 - 69 = D
# * 59 or below = F
#     
#     
# * _Example:_ `letter_grade(85) == 'B'`
def letter_grade(grade):
   if grade >= 90:
      return 'A'
   elif grade <=89 and grade >=80:
      return 'B'
   elif grade <=79 and grade >=70:
      return 'C'
   elif grade <=69 and grade >=60:
      return 'D'
   elif grade <= 59:
      return 'F'
print(letter_grade(90))
   
# 80) Write _another_ function that takes a list of numeric grades and returns their letter grades. Use the function written above in your answer.
# 
# * _Example:_ `letter_grades([85, 62, 90]) == ['B', 'D', 'A']`
def letter_grades_list(grade):
   grades = []
   for i in grade:
      if i >= 90:
          grades.append('A') 
      elif i <=89 and i >=80:
           grades.append('B')
      elif i <=79 and i >=70:
          grades.append('C')
      elif i <=69 and i >=60:
         grades.append('D')
      elif i <= 59:
         grades.append('F')
   return grades
print(letter_grades_list([85, 62, 90]))     

# 81) Write a function that takes in a string and returns the number of vowels in that string. (No, y is not a vowel).
# * _Example:_ `vowel_count('General Assembly') == 5`
def vowel_count(vowel):
   vowels = "aeiouAEIOU"
   count = 0
   for i in vowels:
      count += vowel.count(i)
   return count
print(vowel_count('General Assembly'))
# 82) Write a function that takes in a string and returns that string with its consonants capitalized and vowels lowercased.
# 
# * _Example:_ `toggle_case('General Assembly') == 'GeNeRaL aSSeMBLY'`
#ref(https://stackoverflow.com/questions/62825156/python-vowels-to-lowercase-and-consonants-to-uppercase)
def toggle_case(word):
   new_word = ''
   for i in word:
      if i in "aeiouAEIOU":
         new_word += i.lower()  
      else:
        new_word += i.upper()
   return new_word
print(toggle_case('General Assembly'))

# 83) Write a function that takes in a string and returns that string with its vowels removed.
# * _Example:_ `disemvowel('Python is my favorite language') == 'Pythn s my fvrt lngg'`
#ref(https://www.geeksforgeeks.org/program-remove-vowels-string/)
def disemvowel(without_vowel):
   new_word = ''
   for i in without_vowel:
      if i not in "aeiouAEIOU":
         new_word +=   i 
   return new_word
print(disemvowel('Python is my favorite language')) 

# 84) Write a function that takes in a string and returns that string with its vowels removed _unless it's a one-letter word_, in which case leave the vowel intact. You should use your answer in the previous problem to answer this.
# * _Example:_ `smart_disemvowel('I love Python programming') == 'I lv Pythn prgrmmng'`
def smart_disemvowel(without_vowel):
     new_word = without_vowel.split()
     result = []
     for i in new_word:
       if len(i) == 1 and i in "aeiouAEIOU" :
           result.append(i)
       else:
          for x in "aeiouAEIOU":
             i = i.replace(x, "")
          result.append(i)
     

       
     return " ".join(result) 
      
print(smart_disemvowel('I love Python programming')) 

# 85) Write a function that takes in a string (likely multiple words long) and returns that string with the order of the words reversed.
# * _Example:_ `word_reverser('Data science is cool') == 'cool is science Data'`
def word_reverser(word):
   new_word = word.split()
   result = new_word[::-1]
   return " ".join(result)
print(word_reverser('Data science is cool'))

# 86) Write a function that takes in a string (likely multiple words long) and returns that string with each word reversed, but with the words in the same order.
# * _Example:_ `letter_reverser('Data science is cool') == 'ataD ecneics si looc'`
#ref(https://stackoverflow.com/questions/48952467/python-how-do-i-reverse-every-character-in-a-string-list)
def letter_reverser(word):
   new_word = word.split()
   revers_list = new_word[::-1]
   result =  [x[::-1] for x in revers_list]

   return " ".join(result)
print(letter_reverser('Data science is cool'))

# 87) Write a function that converts a string to "leet speak". Leet speak is a made-up internet language which you replace characters with symbols that look like those characters. For example:
# 
# * _Example:_ `to_leet_speak('i am elite') == '! @M 31!73'`
# * _Hint:_ Recall what `.get()` does when called on a dictionary? Will this help you with spaces or other non-letter characters?
# _Note:_ This problem is borrowed from [this](https://www.codewars.com/kata/toleetspeak) wonderful Codewars challenge!
# 
# Below is the English-to-leet dictionary:
#ref(https://stackoverflow.com/questions/40831897/how-can-i-replace-certain-characters-in-a-string)
LEET_DICT = {'A' : '@', 'B' : '8', 'C' : '(', 'D' : 'D', 'E' : '3',
             'F' : 'F', 'G' : '6', 'H' : '#', 'I' : '!', 'J' : 'J',
             'K' : 'K', 'L' : '1', 'M' : 'M', 'N' : 'N', 'O' : '0',
             'P' : 'P', 'Q' : 'Q', 'R' : 'R', 'S' : '$', 'T' : '7',
             'U' : 'U', 'V' : 'V', 'W' : 'W', 'X' : 'X', 'Y' : 'Y',
             'Z' : '2'}
def to_leet_speak(s):
 s = s.upper()
 for k, v in LEET_DICT.items(): 
    s = s.replace(k, v)
 return s
print(to_leet_speak('i am elite'))



# 87) Write an `is_prime` function that takes in a number and returns a boolean of whether or not that number was prime. (_Hint:_ You already did this in a previous section.)
# 
# * _Example:_ `is_prime(5) == True`
# * _Example:_ `is_prime(6) == False`
#ref(https://stackoverflow.com/questions/15285534/isprime-function-for-python-language)

def is_prime(prime):
  isprime = True
  for i in range(2,int(prime**0.5)+1):
        if prime % i==0:
            return False
  return isprime
print(is_prime(5))
print(is_prime(6))

   
# 88) Write a function that takes in a number and returns the sum of all primes less than or equal to that number. You'll need your answer to the previous problem to answer this.
# * _Example:_ `sum_primes(11) == 2 + 3 + 5 + 7 + 11 == 28`
# * _Bonus:_ Can you do this in one line with a list comprehension?
def sum_primes(prime):
  isprime = 0
  for i in range(2,prime+1):
        if is_prime(i):
          isprime += i
  return isprime
print(sum_primes(11))




# # Section VIII: What's next?

# ## Section VIIIa: Virtual Practice
# 
# Now that we've got a handle on the basics (and a few problems much more difficult than "basic"), what do we do next? If you'd like some more difficult challenges, sign up for [Codewars](https://www.codewars.com)! Codewars is a website in which you are repeatedly given coding challenges that get progressively more difficult. You earn XP and level up, giving you harder and harder problems. Below is an ever-updating list of coding challenges that we recommend. Some of them are Codewars challenges, some from other resources:

# * [Run-length Encoding](https://www.codewars.com/kata/run-length-encoding-1) (Codewars)
# * [Permutations](https://leetcode.com/problems/permutations/) (Leetcode)
# * ["1-Dimensional Candy Crush"](https://leetcode.com/discuss/interview-question/380650/bloomberg-phone-screen-candy-crush-1d) (Leetcode)

# ## Section VIIIb: Real Interview Challenges
# Below are interesting challenges stolen directly from real interviews! These challenges have been reported from both GA students and GA instructors. If you find a good one in your future interviews, please come back and tell us! This section of the ladder is ever-updating.

# ### File Permissions
# In UNIX-like systems (eg, Mac and Linux), the permissions on certain files are given by short 9-character codes. These characters represent the read (**r**), write (**w**), and execute (**x**) permissions of the owner, assigned group, and all users, respectively. For example, the code
# 
# `rwx------`
# 
# means the file owner has all 3 kinds of permissions, but no one else can do anything. Another common code is 
# 
# `rwxr-xr-x`
# 
# which means that everyone can read and execute the file, but only the owner has permission to write to it (that is, to change it). You can see these permissions yourself by typing `ls -l` from your command line!
# 
# In order to further save space, these codes are often saved as a 3-digit number, where each digit corresponds to the sum of the values of `r`, `w`, and `x`. `r` is worth 4, `w` is worth 2, `x` is worth 1, and `-` is worth 0. For example, `rwx------` is shortened to the code `700`, and `rwxr-xr-x` is `755`.
# 
# Your challenge is to write a function that shortens the "permission string" to its corresponding "permission code" (properly known as its "octal notation"). Please note that the output of your function should be an integer, not a string! You can assume the "permission string" is always valid.
# 
# * _Example:_ `permissions_to_octal("rwxr-xr-x") = 755`
def permissions_to_octal(p):
 code = {
          "r":4,
          "w": 2, 
          "x" : 1, 
          "-": 0
         }
 result = 0 
 result2 = 0
 result3 = 0
 p1 = p[:3]
 p2 = p[3:6]
 p3 = p[6:]

 for i in p1:
  if i in code:
    result += code[i] 
        

 for i in p2:
    if i in code: 
     result2 += code[i]
 

 for i in p3:
    if i in code: 
     result3 += code[i]
    
 return str(result) + str(result2) + str(result3)
  
print(permissions_to_octal("rwxr-xr-x"))

        

# ### Grocery Bags
# A large grocery bag can hold 5 items, while a small grocery bag can hold only 1. The numbers of each size bag available may be limited. All items must be placed in a bag and each bag must be filled completely. For example, if we have 16 items, 2 large bags, and 10 small bags, 8 total bags are needed. 2 large bags + 6 small bags = 16 items in 8 bags.
# 
# Write a function to calculate the **minimum** number of bags needed. If it's not possible to meet these conditions, return `-1`.
# 
# * `min_bags(16, 2, 10) = 8`
# * `min_bags(20, 2, 2) = -1`
def min_bags(num_items, avail_large, avail_small):
 larg_uesd = num_items // 5 
 if larg_uesd > avail_large:
        larg_uesd = avail_large
 
 items = num_items- (larg_uesd * 5)

 if items <= avail_small:
        return larg_uesd + items
 else:
    return -1 
print(min_bags(20, 2, 2))



 
    