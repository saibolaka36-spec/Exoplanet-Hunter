import math

# Example observations
star_radius = 1.0  # Solar radii
transit_depth = 0.01

# Calculate planet radius
radius_ratio = math.sqrt(transit_depth)

planet_radius = radius_ratio * star_radius

# Convert to Earth radii
earth_radius = planet_radius * 109.2

print("EXOPLANET HUNTER - MISSION 8")
print("--------------------------------")
print("Star Radius:", star_radius, "Solar radii")
print("Transit Depth:", transit_depth)
print("Planet Radius:", round(earth_radius, 2), "Earth radii")
