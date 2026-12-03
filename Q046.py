# Q046: Write a program to accept five subject marks from the user and display their total.
total = 0
for i in range(1, 6):
    mark = float(input(f"Enter marks for subject {i}: "))
    total += mark
print("Total Marks:", total)
