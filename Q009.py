# Q009: Write a program to swap two variables using a temporary variable.
a = 5
b = 10
print(f"Before swapping: a = {a}, b = {b}")

temp = a
a = b
b = temp

print(f"After swapping: a = {a}, b = {b}")
