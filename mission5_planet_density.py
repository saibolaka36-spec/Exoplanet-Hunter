# EXOPLANET HUNTER - MISSION 5

import numpy as np

# Published reference measurements
planet_mass = 3.24
planet_radius = 1.47

# Earth average density
earth_density = 5.514

# Calculate relative density
density = earth_density * (
    planet_mass / planet_radius**3
)

print("EXOPLANET HUNTER")
print("MISSION 5: PLANET DENSITY")
print("--------------------------")

print("Target: Kepler-10b")
print("Mass:", planet_mass, "Earth masses")
print("Radius:", planet_radius, "Earth radii")

print("Estimated density:", round(density, 2), "g/cm3")

print("--------------------------")
print("MISSION 5 COMPLETED")
