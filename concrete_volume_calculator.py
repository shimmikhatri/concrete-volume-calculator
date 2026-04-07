# Concrete Volume Calculator for a Rectangular Slab

# Taking input from user
length = float(input("Enter length of slab (in meters): "))
width = float(input("Enter width of slab (in meters): "))
thickness = float(input("Enter thickness of slab (in meters): "))

# Calculations
area = length * width
volume = area * thickness

# Output results
print("\n--- Results ---")
print(f"Area of slab: {area:.2f} square meters")
print(f"Volume of concrete required: {volume:.2f} cubic meters")
