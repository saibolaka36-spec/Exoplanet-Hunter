import numpy as np

# Mission 3: Exoplanet Radius Calculation

# Example transit measurements
normal_flux = 1.000
minimum_flux = 0.990

# Assume host star radius (in solar radii)
star_radius = 1.0

# Calculate transit depth
transit_depth = normal_flux - minimum_flux

# Calculate planet-to-star radius ratio
radius_ratio = np.sqrt(transit_depth)

# Calculate planet radius in solar radii
planet_radius_solar = star_radius * radius_ratio

# Convert solar radii to Earth radii
planet_radius_earth = planet_radius_solar * 109.1

print("EXOPLANET HUNTER - MISSION 3")
print("--------------------------------")
print("Transit Depth:", transit_depth)
print("Radius Ratio:", radius_ratio)
print("Planet Radius (Solar):", planet_radius_solar)
print("Planet Radius (Earth):", planet_radius_earth)
print("--------------------------------")
print("Mission 3 calculation completed!")
