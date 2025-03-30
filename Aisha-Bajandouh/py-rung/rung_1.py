# Python Ladder Challenges - Script Version

# Author: Tim Book

"""
Climb the Ladder!
Our class moves quickly! Sometimes, it feels like we make leaps in logic that are a bit too big.
Learn Python _slowly_, by doing many, many examples. Problems start out easy and progressively get harder.
"""

# Section I: Numbers, Variables, and Math

# 1) What is 123456789 times 987654321?
# Write your answer below:
a = 123456789
b = 987654321
print(a * b)


# 2) Create a variable called `mass` that is equal to 100.
mass =100

# 3) Create a variable called `velocity` that is equal to 5.
velocity = 5

# 4) Compute the momentum of the object using the formula: p = mass * velocity.
p = mass * velocity 
print(p)

# 5) Compute the kinetic energy using the formula: K = (1/2) * mass * velocity**2.
K = (1/2) * mass * velocity**2
print(K)

# How much icing do you need?
# Let's calculate the area needed to ice a doughnut with a hole and sprinkles.

# 6) Create a variable `pi` and set it to 3.141.
pi = 3.141

# 7) Define the variables for the doughnut's dimensions: 
# `R` = 13.425 (large circle radius), `r` = 4.792 (small circle radius), `s` = 3.28 (sprinkle side length).
R = 13.425
r = 4.792
s = 3.28

# 8) Compute the area of the large circle using the formula: A = pi * R**2.
A = pi * R**2
print(A)
# 9) Compute the area of the small circle (hole) using the same formula.
A = pi * r**2
print(A)

# 10) Compute the area of a sprinkle triangle using A = (1/2) * s * s.
A = (1/2) * s * s
print(A)
# 11) Compute the total icing area: large circle area - small circle area.

total_icing = R - r 
print(total_icing)

# Part II: Strings

# 12) Create a variable `name` and assign it your name as a string.
name = 'Aisha'

# 13) Introduce yourself by concatenating strings or using an f-string.
print(f'Hi, my name is {name}')

# 14) Define `fact` as "Python programming is fun."
fact = 'Python programming is fun.'

# 15) Extract the letter 'o' from "Python" using indexing.
print(fact[4])

# 16) Extract the letter 'u' from "fun" using a negative index.
print(fact[-2])


# 17) Slice `fact` to extract "programming".
x = slice(7, 18)
print(fact[x])
# 18) Convert `fact` to uppercase.
print(fact.upper())


# 19) Replace the period in `fact` with an exclamation mark.
print(fact.replace('.','!'))


# 20) Use `.split()` to extract the second word of `fact`.
print(fact.split()[1])

# 21) Reverse `fact`.
print(fact[::-1])

# 22) Check if `fact` contains the letter 'y' using the `in` keyword.
#ref(https://stackoverflow.com/questions/4877844/how-would-i-check-a-string-for-a-certain-letter-in-python)

if 'y' in fact:
       print("true")
# 23) Count the occurrences of the letter 'o' in `fact`.
#ref(https://www.w3schools.com/python/ref_string_count.asp)
print(fact.count("o"))