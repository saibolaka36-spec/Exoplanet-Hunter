import math

# EXOPLANET HUNTER - MISSION 7

# Kepler-10 star properties
star_temperature = 5491
star_radius_solar = 0.98

# Orbital distance from Mission 6
orbital_distance_au = 0.01738

# Convert solar radius and AU to same units
solar_radius_au = 0.00465047

star_radius_au = star_radius_solar * solar_radius_au

# Calculate equilibrium temperature
planet_temperature = star_temperature * math.sqrt(
    star_radius_au / (2 * orbital_distance_au)
)

print("EXOPLANET HUNTER")
print("MISSION 7: PLANET TEMPERATURE")
print("--------------------------------")

print("Target: Kepler-10b")
print("Star temperature:", star_temperature, "K")
print("Orbital distance:", orbital_distance_au, "AU")

print("Estimated temperature:",
      round(planet_temperature, 2), "K")

print("--------------------------------")
print("MISSION 7 COMPLETED")
