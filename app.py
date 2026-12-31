import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Exoplanet Hunter",
    page_icon="🪐",
    layout="wide"
)

st.title("🪐 Exoplanet Hunter")
st.subheader("A Beginner Exoplanet Research Project")

st.write(
    "Explore exoplanets using transit photometry "
    "and basic orbital calculations."
)

st.sidebar.header("Research Tools")

tool = st.sidebar.selectbox(
    "Choose a tool",
    ["Planet Radius Calculator", "Orbital Distance Calculator",
     "Transit Light Curve"]
)

if tool == "Planet Radius Calculator":
    st.header("Planet Radius Calculator")

    star_radius = st.number_input(
        "Star radius (in solar radii)", value=1.0, min_value=0.001
    )
    depth = st.number_input(
        "Transit depth (%)", value=1.0, min_value=0.001
    )

    planet_radius = star_radius * np.sqrt(depth / 100)

    st.success(f"Planet radius = {planet_radius:.4f} solar radii")
    st.info(f"Planet radius = {planet_radius * 109.1:.2f} Earth radii")

elif tool == "Orbital Distance Calculator":
    st.header("Orbital Distance Calculator")

    period = st.number_input(
        "Orbital period (days)", value=365.25, min_value=0.001
    )
    mass = st.number_input(
        "Star mass (solar masses)", value=1.0, min_value=0.001
    )

    distance = (mass * (period / 365.25) ** 2) ** (1 / 3)

    st.success(f"Orbital distance = {distance:.4f} AU")

elif tool == "Transit Light Curve":
    st.header("Simulated Transit Light Curve")

    time = np.linspace(-0.1, 0.1, 300)
    flux = np.ones_like(time)
    flux[np.abs(time) < 0.025] = 0.99

    fig, ax = plt.subplots()
    ax.plot(time, flux)
    ax.set_xlabel("Time (days)")
    ax.set_ylabel("Relative Brightness")
    ax.set_title("Exoplanet Transit Signal")
    ax.grid(True)

    st.pyplot(fig)

st.divider()
st.caption("Exoplanet Hunter | Research Project v1.0")
