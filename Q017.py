# Q017: Write a program to convert distance from kilometres to metres and centimetres.
km = float(input("Enter distance in kilometres: "))
metres = km * 1000
centimetres = km * 100000

print(f"Metres: {metres} m")
print(f"Centimetres: {centimetres} cm")
