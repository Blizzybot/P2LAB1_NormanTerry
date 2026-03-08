# Terry Norman
# March 5, 2026
# P2LAB1
# This program will calculate the diameter, circumference, and area of a circle given the radius.

import math

# Get the radius from the user
radius = float(input("Enter the radius of the circle: "))

# Calculate the diameter
diameter = 2 * radius

# Calculate the circumference
circumference = 2 * math.pi * radius

# Calculate the area
area = math.pi * radius**2

# Display the results
print(f"The diameter of the circle is {diameter}")
print(f"The circumference of the circle is {circumference}")
print(f"The area of the circle is {area}")