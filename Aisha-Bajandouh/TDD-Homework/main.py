#1
def fizzbuzz(n):
 if n < 0:
    return "0" 
 elif n == 0:
    return "0"
  
 if n % 3 == 0 and n % 5 == 0:
    return "FizzBuzz"
 elif n % 5 == 0 :
    return "Buzz" 
 elif n % 3 == 0:
    return  "Fizz"
 else:
    return str(n)
 
#2 
def is_palindrome(s: str) -> bool:
    import re 
    last_indx = len(s)-1
    line = len(s)//2
    for i in range(0, line):
        if s[i] != s[last_indx-i]:
            return False
        return True
    
    if s == "":
        return False 
    elif len(s) < 1:
        return False
    elif s.lower() and s.upper():
        return False
    elif s == re.sub(r'[\W_]+', '', s).lower():
            return False 
  
    
    
    

#3
def is_prime(n: int) -> bool:
    if n <= 1:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(n**0.5) + 1, 2):
        if n % i == 0:
            return False
    return True

#4
def are_anagrams(str1: str, str2: str) -> bool:
   import re
   str1_new = re.sub(r'[\W_]+', '', str1).lower()
   str2_new = re.sub(r'[\W_]+', '', str2).lower()

   if sorted(str1_new) == sorted(str2_new):
      return True 
   else:
      return False 
       
#5 
def convert_temperature(value: float, unit: str) -> float:
 if type(value) not in (int, float):
       return "value type is wrong"
 
 if unit not in ["C", "F"]:
    return "unit is wrong "
 
 if unit == "C" and value < -273.15:
    return "temperature is under the coldest poit "

 elif unit =="F" and value < -459.67:
    return "temperature is under the coldest poit "

 
 if unit == "C":
    return (value * 1.8) + 32
 elif unit == "F":
    return (value -32)/1.8


#6
def is_valid_password(password: str) -> bool:
 if len(password) < 8 or len(password) > 8:
      return  False
 elif not any(char.isupper() for char in password):
       return  False
 elif not any(char.isdigit() for char in password):
       return  False
 elif not any(char.islower() for char in password):
       return  False 
 elif password in ['$', '@', '#', '%', '_', '-']:
     return False
 else:
     return True
 
 

   

