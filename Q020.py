# Q020: Write a program to calculate the quotient and remainder of two numbers.
dividend = int(input("Enter dividend: "))
divisor = int(input("Enter divisor: "))

quotient = dividend // divisor
remainder = dividend % divisor

print("Quotient:", quotient)
print("Remainder:", remainder)
