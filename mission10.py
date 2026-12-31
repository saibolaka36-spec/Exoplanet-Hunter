import math

print("EXOPLANET HUNTER")
print("FINAL MISSION 10")
print("---------------------------")

# Star information
star_radius = 1.0
star_mass = 1.0

# Planet observations
transit_depth = 0.01
orbital_period = 1.0

# Calculate planet radius
radius_ratio = math.sqrt(transit_depth)
planet_radius = radius_ratio * star_radius
earth_radius = planet_radius * 109.2

# Calculate orbital distance
orbital_distance = (
    star_mass * orbital_period**2
) ** (1/3)

# Planet classification
if earth_radius < 2:
    classification = "Small planet"
elif earth_radius < 6:
    classification = "Super-Earth / Neptune-size range"
else:
    classification = "Giant planet"

# Display results
print("Planet Radius:", round(earth_radius, 2), "Earth radii")
print("Orbital Period:", orbital_period, "years")
print("Orbital Distance:", round(orbital_distance, 3), "AU")
print("Classification:", classification)

print("---------------------------")
print("MISSION COMPLETED")
