# ==========================================
# Day 58 — Lambda, Closures & Decorators
# ==========================================

# ------------------------------------------
#  LAMBDA FUNCTIONS
# ------------------------------------------

# Lambda function as a calculation operation
addition = lambda a, b: a + b
subtraction = lambda a, b: a - b
multiplication = lambda a, b: a * b

print("Lambda Functions:")
print(addition(10, 5))
print(subtraction(10, 5))
print(multiplication(10, 5))

# Passing a lambda function as an argument
def calculate(operation, a, b):
    return operation(a, b)

print(calculate(addition, 20, 10))
print(calculate(lambda x, y: x / y, 20, 5))