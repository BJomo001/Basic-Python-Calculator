A = float(input("Please enter the first number:"))
X = input("Please enter the operator (+, -, *, /):")
B = float(input("Please enter the second number:"))

if A == 0 or B == 0 and X == "/":
    print("Error: Division by zero is not logically possible.")
elif X == "+":
    result = A + B
elif X == "-":
    result = A - B
elif X == "*":
    result = A * B
elif X == "/":
    result = A / B
else:
    print(f"{X} is an invalid operator. Please use +, -, *, or /.")

print("The answer is:", round(result, 4))