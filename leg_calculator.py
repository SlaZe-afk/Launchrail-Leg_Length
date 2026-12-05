import streamlit as st

st.title("Ballast Calculator (without impact of windspeed)")

# Input Parameter
rail_length = st.slider("Rail Length (m)", min_value=0.1, max_value=40.0, value=30.0, step=0.5)
rail_mass_per_m = st.slider("Rail Mass per Meter (kg/m)", min_value=3.0, max_value=10.0, value=5.55, step=0.05)
rocket_mass = st.slider("Rocket Mass (kg)", min_value=0.1, max_value=150.0, value=50.0, step=0.1)
distance_rocket_to_hinge = st.slider("Distance from Rocket Center of Mass to Hinge (m)", min_value=0.1, max_value=6.0, value=3.0, step=0.1)
leg_mass_front = st.slider("Leg Mass (front, combined, kg)", min_value=50.0, max_value=400.0, value=200.0, step=0.5)
leg_length_front = st.slider("Leg Length (front, single leg, m)", min_value=1.0, max_value=9.0, value=2.0, step=0.1)
ballast_mass_front = st.slider("Ballast Mass (front, combined, kg)", min_value=0.0, max_value=500.0, value=100.0, step=1.0)
leg_mass_back = st.slider("Leg Mass (back, kg)", min_value=50.0, max_value=300.0, value=100.0, step=0.5)
leg_length_back = st.slider("Leg Length (back, m)", min_value=1.0, max_value=9.0, value=2.0, step=0.1)
base_weight = st.slider("Base Weight (kg)", min_value=50.0, max_value=200.0, value=100.0, step=1.0)

# Schwerpunkte (x = 0 am Gelenk, + vorne, - hinten)
cm_rail = rail_length / 2
masse_rail = rail_length * rail_mass_per_m

cm_rocket = distance_rocket_to_hinge

cm_leg_front = 0.5 * (leg_length_front / 3)
cm_ballast_front = 0.5 * (leg_length_front - 0.5)

cm_leg_back = -1.0 + (-leg_length_back / 3)
cm_ballast_back = -1.0 + (-leg_length_back + 0.5)

cm_base = -0.5

# Feste Kippkante (Linie zwischen den vorderen Beinspitzen)
kippkante = leg_length_front * 0.5

# Summen aller übrigen Komponenten (ohne hinteren Ballast)
masse_rest = masse_rail + rocket_mass + leg_mass_front + ballast_mass_front + leg_mass_back + base_weight
moment_rest = (
    cm_rail * masse_rail
    + cm_rocket * rocket_mass
    + cm_leg_front * leg_mass_front
    + cm_ballast_front * ballast_mass_front
    + cm_leg_back * leg_mass_back
    + cm_base * base_weight
)

# Benötigter Ballast hinten (für Schwerpunkt genau auf der Kippkante)
ballast_needed_back = max(0.0, (moment_rest - kippkante * masse_rest) / (kippkante - cm_ballast_back))

# Kontrolle: Schwerpunkt mit dem berechneten Ballast (= kippkante, falls ballast_needed_back > 0)
schwerpunkt = (moment_rest + ballast_needed_back * cm_ballast_back) / (masse_rest + ballast_needed_back)

st.metric("Needed ballast (back)", f"{ballast_needed_back:.2f} kg")
st.metric("Resulting Center of Mass (x)", f"{schwerpunkt:.2f} m (Kippkante: {kippkante:.2f} m)")