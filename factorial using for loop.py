def factorial(n):                     # Define a function to calculate factorial
    
    result = 1
    for i in range(2, n + 1):         # Making for loop for finding factorial
        result *= i
    return result

a = int(input('Enter a number: '))    # Taking Input and calling function
result = factorial(a)

print(f"The factorial of {a} is {result}") # Print the output
