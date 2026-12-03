import numpy as np
import streamlit as st

st.title("Leg-length Calculator (without impact of windspeed)")

rail_length = st.slider("Rail Length (m)", min_value=0.1, max_value=30.0, value=20.0, step=0.1)
rocket_mass = st.slider("Rocket Mass (kg)", min_value=0.1, max_value=150.0, value=50.0, step=0.1)
leg_mass = st.slider("Leg Mass (all four, kg)", min_value=0.1, max_value=400.0, value=200.0, step=0.1)
total_weights = st.slider("Total added Ballast (kg)", min_value=0.0, max_value=500.0, value=100.0, step=1.0)
max_angle = st.slider("Max Angle (degrees)", min_value=0.0, max_value=90.0, value=70.0, step=1.0)
safety_factor = st.slider("Safety Factor", min_value=1.0, max_value=5.0, value=2.0, step=0.1)

rail_mass = rail_length * 7.75

total_rail_weight = st.slider("Total Rail Weight (kg)", min_value=0.0, max_value=300.0, value=155.0, step=0.1)
total_base_mass = st.slider("Total Base Mass (incl. Hydraulic system etc. , kg)", min_value=0.0, max_value=500.0, value=100.0, step=0.5)

Center_of_mass_RR_distance = ((rocket_mass * rail_length) + ((rail_length/2)*total_rail_weight))/(rocket_mass + total_rail_weight)
d_2 = np.cos(np.radians(max_angle))*Center_of_mass_RR_distance

d_1 = (d_2*(rocket_mass + total_rail_weight))/((leg_mass + total_weights + total_base_mass) + (rocket_mass + total_rail_weight))

Beinlänge = np.sqrt(2)*d_1 * safety_factor

st.metric("needed leglength: ", f"{Beinlänge:.2f}", " m")


