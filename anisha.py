# Swapping of two numbers in Python

# Take user input
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("\nBefore swapping:")
print("a =", a, "b =", b)

# Swap using tuple assignment
a, b = b, a

print("\nAfter swapping:")
print("a =", a, "b =", b)
