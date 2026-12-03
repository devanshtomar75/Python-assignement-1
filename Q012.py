# Q012: Write a program to calculate the area and circumference of a circle.
import math

radius = float(input("Enter radius of the circle: "))
area = math.pi * radius ** 2
circumference = 2 * math.pi * radius

print(f"Area: {area:.2f}")
print(f"Circumference: {circumference:.2f}")
