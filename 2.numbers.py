# 1. Using format() function
result = format(145, 'o')
print("Formatted result:", result)
print("Representation used: Octal")

# 2. Area of circular pond and total water
pi = 3.14
radius = 84

area = pi * radius * radius
print("Area of pond:", area)

water_per_sq_meter = 1.4
total_water = area * water_per_sq_meter
print("Total water in pond:", int(total_water), "liters")

# 3. Speed calculation
distance = 490   # in meters
time_minutes = 7
time_seconds = time_minutes * 60

speed = distance / time_seconds
print("Speed in meters per second:", int(speed))
