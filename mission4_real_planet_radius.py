import numpy as np

# EXOPLANET HUNTER - MISSION 4

star_radius = 0.98
transit_depth = 0.000184

radius_ratio = np.sqrt(transit_depth)

planet_radius_solar = star_radius * radius_ratio

planet_radius_earth = planet_radius_solar * 109.1

print("EXOPLANET HUNTER")
print("MISSION 4: REAL PLANET RADIUS")
print("------------------------------")

print("Target: Kepler-10")
print("Transit depth:", transit_depth)
print("Radius ratio:", radius_ratio)
print("Planet radius:", planet_radius_earth, "Earth radii")

print("------------------------------")
print("MISSION 4 COMPLETED")
