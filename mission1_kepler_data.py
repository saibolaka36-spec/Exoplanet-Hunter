import lightkurve as lk
import matplotlib.pyplot as plt

print("================================")
print("       EXOPLANET HUNTER")
print("================================")

# 1. Search NASA Kepler observations
print("\nSearching NASA Kepler data...")

search_result = lk.search_lightcurve(
    "Kepler-10",
    mission="Kepler",
    author="Kepler",
    cadence="long"
)

# 2. Display available observations
print("\nAvailable observations:")
print(search_result)

# 3. Download the first available observation
print("\nDownloading NASA data...")

if len(search_result) == 0:
    print("No Kepler data found.")
else:
    lc = search_result[0].download()

    # 4. Remove invalid measurements
    lc = lc.remove_nans()
    lc = lc.remove_outliers()

    # 5. Normalize brightness
    normalized_lc = lc.normalize()

    # 6. Display light curve
    print("\nNASA data downloaded successfully!")
    print("Number of observations:", len(normalized_lc))

    normalized_lc.plot()
    plt.title("Kepler-10 - NASA Light Curve")
    plt.ylabel("Normalized Brightness")
    plt.show()

print("\nEXOPLANET HUNTER MISSION 1 COMPLETE")
