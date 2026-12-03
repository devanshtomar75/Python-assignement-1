# Q018: Write a program to calculate the volume of a cube and a cuboid.
side = float(input("Enter side of the cube: "))
cube_volume = side ** 3
print("Volume of Cube:", cube_volume)

length = float(input("Enter length of the cuboid: "))
breadth = float(input("Enter breadth of the cuboid: "))
height = float(input("Enter height of the cuboid: "))
cuboid_volume = length * breadth * height
print("Volume of Cuboid:", cuboid_volume)
