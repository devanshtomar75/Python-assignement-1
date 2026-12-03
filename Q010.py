# Q010: Write a program to swap two variables without using a temporary variable.
a = 5
b = 10
print(f"Before swapping: a = {a}, b = {b}")

a, b = b, a

print(f"After swapping: a = {a}, b = {b}")
