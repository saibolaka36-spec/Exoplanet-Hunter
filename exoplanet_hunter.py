import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

print("=" * 45)
print("       EXOPLANET HUNTER")
print("   Searching for Hidden Exoplanets")
print("=" * 45)

# STEP 1: Generate observation times
time = np.arange(0, 10, 0.02)

# STEP 2: Simulate the brightness of a star
brightness = np.ones(len(time))

# STEP 3: Simulate a planet passing in front of the star
planet_period = 3.0       # Orbital period in days
transit_duration = 0.12   # Transit duration in days
transit_depth = 0.015     # 1.5% brightness decrease

for center in np.arange(1.5, 10, planet_period):
    in_transit = np.abs(time - center) < transit_duration / 2
    brightness[in_transit] -= transit_depth

# STEP 4: Add small measurement noise
np.random.seed(42)
noise = np.random.normal(0, 0.0015, len(time))
brightness += noise

# STEP 5: Calculate baseline brightness
baseline = np.median(brightness)

# STEP 6: Search for brightness dips
threshold = baseline - 0.005
dip_indices = np.where(brightness < threshold)[0]

# Group nearby points into individual transit events
transit_events = []

if len(dip_indices) > 0:
    current_event = [dip_indices[0]]

    for index in dip_indices[1:]:
        if index - current_event[-1] <= 2:
            current_event.append(index)
        else:
            transit_events.append(current_event)
            current_event = [index]

    transit_events.append(current_event)

# STEP 7: Estimate the transit depth
minimum_brightness = np.min(brightness)
estimated_depth = (baseline - minimum_brightness) / baseline * 100

# STEP 8: Display results
print("\nANALYSIS RESULTS")
print("-" * 35)
print(f"Baseline brightness: {baseline:.4f}")
print(f"Minimum brightness:  {minimum_brightness:.4f}")
print(f"Estimated maximum dip: {estimated_depth:.2f}%")
print(f"Possible transit events: {len(transit_events)}")

if len(transit_events) > 0:
    print("\nPOSSIBLE TRANSIT SIGNAL DETECTED!")
else:
    print("\nNo clear transit signal detected.")

# STEP 9: Plot the light curve
plt.figure(figsize=(12, 6))

plt.plot(time, brightness, ".", markersize=3,
         label="Star brightness")

plt.axhline(baseline, linestyle="--",
            label="Baseline brightness")

plt.xlabel("Time (days)")
plt.ylabel("Normalized brightness")
plt.title("EXOPLANET HUNTER - Stellar Light Curve")
plt.legend()
plt.grid(True, alpha=0.3)

# Highlight possible transit observations
plt.scatter(time[dip_indices], brightness[dip_indices],
            s=12, label="Possible transit signal")

plt.tight_layout()

# STEP 10: Save the graph
output_folder = Path("results/plots")
output_folder.mkdir(parents=True, exist_ok=True)

plt.savefig(output_folder / "first_lightcurve.png",
            dpi=300)

print("\nGraph saved to:")
print("results/plots/first_lightcurve.png")

plt.show()

print("\nExoplanet Hunter analysis completed!")
