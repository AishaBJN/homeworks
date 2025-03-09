class FormulaError(Exception):
    pass

def calculate():
        
    
        user_input = input("Enter a formula: ")
     
        formula = user_input.split()
        
        if len(formula) != 3 or len(formula) < 3:
            raise FormulaError("Invalid input must be num1 (+) or (-) num2")
        
        try:
            num1 = float(formula[0])
            num2 = float(formula[2])
        except ValueError:
            raise FormulaError("Invalid value must be number")
        
        operator = formula[1]
        if operator not in ['+', '-']:
            raise FormulaError("Invalid operator must be (+) or (-)")
        
        if operator == '+':
            result = num1 + num2
        else:
            result = num1 - num2
        
        print(result)

calculate()


import math
def square():
     
     
     user_input = input("please Enter 3 numbers comma-separated: ")
     user_input = user_input.split(",")
     
     C = 50 
     H = 30 

     results = []

     for D in user_input:
        try:
           Q = round(math.sqrt(2 * C * int(D) / H))
           results.append(Q)
        
        except ValueError:
            raise FormulaError("Invalid value ")
       
     print(results)

square()