# Tuple of fixed coordinates (x, y)
coordinates = (35.7, -1.3)   # latitude, longitude

print("Coordinates:", coordinates)

# Unpack into variables
latitude, longitude = coordinates
print("Latitude:", latitude)
print("Longitude:", longitude)

# Check if a value exists
if 35.7 in coordinates:
    print("Latitude found in coordinates ✅")

# Count & index
print("Count of 35.7:", coordinates.count(35.7))
print("Index of -1.3:", coordinates.index(-1.3))
