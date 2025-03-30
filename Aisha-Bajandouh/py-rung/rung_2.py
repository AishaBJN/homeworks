friends = ["Alice", "Bob", "Charlie", "Debbie"]

# Section IV: Conditionals and Loops

# 34) Print out the numbers 1 through 10.
for i in range(11):
    print(i) 


# 35) Print out the odd numbers between 1 and 20 using the third parameter in range().
for i in range(1, 20, 2):
    print(i)


# 36) Print out the odd numbers between 1 and 20 by checking if the number is even before printing.
#ref(https://www.geeksforgeeks.org/python-program-to-print-all-odd-numbers-in-a-range/)

for i in range(1, 20):
    if i % 2 != 0:
        print(i)

# 37) Print the Sum of the first 100 integers.
print(sum(range(101)))


# 38) Print "PERSON IS AWESOME!" for each friend in the list.
for f in friends:
    print(f'{f}  IS AWESOME!')  


# 39) Print different messages based on whether a friend's name ends in a vowel.
vowels = "aeiouAEIOU"
for i in friends:
 if i[-1] in vowels:
    print(f"{i} ends with a vowel!")

     
# 40) Print "Fizz" if a number is divisible by 3, otherwise print the number.
num = 9

if num % 3 == 0:
   print("Fizz")
else:
   print(num)

# 41) Print "Buzz" if a number is divisible by 5, otherwise print the number.
num = 15

if num % 5 == 0:
   print("Buzz")
else:
   print(num)
# 42) Write a loop that will satisfy both 40 and 41, but also print 'FizzBuzz' if the number is divisible by both 3 and 5.

for i in range(1, 16): 
    if i % 3 == 0 and i % 5 == 0:
        print("FizzBuzz")
    elif i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    else:
        print(i)

# 43) Define a variable called sentence.
sentence = 'hi my name is Aisha'


# 44) Count the number of vowels in the sentence.
vowels = "aeiouAEIOU"
count = 0
for i in sentence:
    if i in vowels:
      count += 1 
      
print(count) 
     

# 45) Remove vowels from the sentence.
no_vowels = ""
for i in sentence:
   if i not in vowels:
      no_vowels += i
print(no_vowels)

# 46) Check if a number is prime.
#ref(https://stackoverflow.com/questions/15285534/isprime-function-for-python-language)

num = 5
for i in range(2,int(num **0.5)+1):
        if num % i== 0:
            print(False)
        else:
           print(True)


# 47) Check if a number is a palindrome.
#ref(https://www.geeksforgeeks.org/check-if-a-number-is-palindrome/)
num2 = '12321' 
for i in range(len(num2) // 2):
   if num2[i] !=  num2[len(num2)- i - 1]:
     print(False)
     break
   else:
      print(True)
      break
   






# 48) Find the largest palindrome from the product of two two-digit numbers.
# ref(https://github.com/imsoumen/HackerRank/blob/master/Challenges/Largest_Palindrome_Product.py)
max = 0 
for i in range(10, 100):
   for x in range(10,100):
      product = i * x 
      if str(product) == str(product)[::-1]:
       if product > max: 
        max = product
print(max) 

# Section V: List Comprehensions

# 49) Create a list of numbers 1 through 10.
num = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# 50) Create a list of the squares of numbers 1 through 10.
squares = []
for i in num:
  squares.append(i ** 2)
print(squares)
# 51) Create a list of even numbers between 18 and 47.
even = []
for i in range(18,48):
    if i % 2 == 0:
     even.append(i)
print(even)
# 52) Create a list of squares of even numbers between 1 and 20.
squares_even = []
for i in range(1,21):
 if i % 2 == 0  and i :
   squares_even.append(i ** 2)
print(squares_even)
      
# 53) Sum of cubes of numbers between 7 and 37.
sum_cube = 0
for x in range(7, 38):
 sum_cube += x ** 3
print(sum_cube)  

# 54) List of numbers divisible by 3 or 5 between 1 and 30.
list_num = []
for i in range(1 , 31):
   if i % 3 == 0 or i % 5 == 0 :
      list_num.append(i)
print(list_num)