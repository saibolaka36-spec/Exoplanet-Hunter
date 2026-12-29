import lightkurve as lk
import numpy as np

print("================================")
print("      EXOPLANET HUNTER")
print("       MISSION 2: BLS")
print("================================")

# 1. Download Kepler-10 observations
print("\nDownloading Kepler-10 data...")

search_result = lk.search_lightcurve(
    "Kepler-10",
    mission="Kepler",
    author="Kepler",
    cadence="long"
)

if len(search_result) == 0:
    print("No data found!")
    raise SystemExit

lc = search_result[0].download()

# 2. Clean the data
lc = lc.remove_nans().remove_outliers()

# 3. Normalize brightness
lc = lc.normalize()

# 4. Remove long-term trends
flat_lc = lc.flatten()

# 5. Search for possible transit periods
print("\nRunning BLS algorithm...")

periods = np.linspace(0.5, 20, 10000)

bls = flat_lc.to_periodogram(
    method="bls",
    period=periods,
    frequency_factor=500
)

# 6. Find the strongest signal
best_period = bls.period_at_max_power
best_time = bls.transit_time_at_max_power
best_duration = bls.duration_at_max_power
best_depth = bls.depth_at_max_power

print("\n========== RESULTS ==========")

print(f"Best orbital period: {best_period.value:.5f} days")
print(f"Transit duration: {best_duration.to_value('day'):.5f} days")
print(f"Transit depth: {best_depth.value:.6f}")
print(f"Transit reference time: {best_time.value:.5f}")

# 7. Plot BLS periodogram
bls.plot()
import matplotlib.pyplot as plt
plt.title("Kepler-10 BLS Periodogram")
plt.show()

# 8. Phase-fold the light curve
folded_lc = flat_lc.fold(
    period=best_period,
    epoch_time=best_time
)

folded_lc.plot()
plt.title("Kepler-10 Phase-Folded Light Curve")
plt.show()

print("\nMISSION 2 COMPLETED!")
