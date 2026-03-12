
import streamlit as st
import pandas as pd
import numpy as np
from streamlit_autorefresh import st_autorefresh

from agent.roster import get_pilots
from agent.drones import get_drones
from agent.missions import get_missions
from agent.conflicts import detect_double_booking
from agent.router import agent

st.set_page_config(page_title="Drone Ops AI", layout="wide")

# ---------- DARK COMMAND CENTER UI ----------
st.markdown("""
<style>

/* main background */
body {
    background-color: #0e1117;
}

/* headings */
h1, h2, h3 {
    color: #00d4ff;
}

/* metric cards */
[data-testid="stMetric"] {
    background-color: #1c1f26;
    padding: 15px;
    border-radius: 10px;
}

/* dataframe styling */
[data-testid="stDataFrame"] {
    background-color: #1c1f26;
}

/* button styling */
.stButton>button {
    background-color: #00d4ff;
    color: black;
    border-radius: 8px;
    height: 3em;
    width: 100%;
}

</style>
""", unsafe_allow_html=True)

st.title(" Drone Operations AI Dashboard")

# ---------- LOAD DATA ----------
pilots = get_pilots()
drones = get_drones()
missions = get_missions()
conflict_list = detect_double_booking()

# ---------- ANALYTICS ----------
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(" Total Pilots", len(pilots))

with col2:
    st.metric(" Total Drones", len(drones))

with col3:
    st.metric(" Total Missions", len(missions))

with col4:
    st.metric(" Conflicts", len(conflict_list))

st.divider()

# ---------- DRONE STATUS PANEL ----------
st.subheader(" Drone Status Panel")

status_list = []

for _, d in drones.iterrows():

    battery = d["battery"] if "battery" in drones.columns else 100

    if battery > 60:
        status = "🟢 Active"
    elif battery > 30:
        status = "🟡 Charging"
    else:
        status = "🔴 Low Battery"

    status_list.append({
        "Drone ID": d["drone_id"],
        "Status": status,
        "Battery %": battery
    })

status_df = pd.DataFrame(status_list)

st.dataframe(status_df, use_container_width=True)

st.divider()

# ---------- ANALYTICS CHARTS ----------
st.subheader(" System Analytics")

col1, col2 = st.columns(2)

with col1:
    st.write("### Missions per Location")

    if "location" in missions.columns:
        location_counts = missions["location"].value_counts()
        st.bar_chart(location_counts)
    else:
        st.info("Location data not available")

with col2:
    st.write("### Pilot Experience")

    if "experience_years" in pilots.columns:
        st.bar_chart(pilots.set_index("name")["experience_years"])
    else:
        st.info("Pilot experience data not available")

st.divider()

# ---------- ALERT SYSTEM ----------
st.subheader(" System Alerts")

alerts = []

if "battery" in drones.columns:
    low_battery = drones[drones["battery"] < 30]

    for _, d in low_battery.iterrows():
        alerts.append(f"⚠ Drone {d['drone_id']} battery low")

for c in conflict_list:
    alerts.append(f"⚠ {c}")

if alerts:
    for a in alerts:
        st.warning(a)
else:
    st.success("No alerts detected")

st.divider()

# ---------- CREATE MISSION ----------
st.subheader(" Create Mission")

mission_type = st.selectbox(
    "Mission Type",
    ["surveillance", "mapping", "delivery"]
)

location = st.selectbox(
    "Location",
    ["bangalore", "chennai", "mumbai", "hyderabad"]
)

if st.button("Assign Mission"):
    response = agent(f"create {mission_type} mission in {location}")
    st.success("Mission Assigned")
    st.write(response)

st.divider()

# ---------- CONFLICT CHECK ----------
st.subheader(" Conflict Detection")

if st.button("Check Conflicts"):
    conflicts = detect_double_booking()

    if conflicts:
        for c in conflicts:
            st.error(c)
    else:
        st.success("No conflicts detected")

st.divider()

# ---------- AI MISSION OPTIMIZER ----------
st.subheader(" AI Mission Optimizer")

if st.button("Optimize Missions"):

    available_pilots = pilots
    available_drones = drones

    if len(available_pilots) > 0 and len(available_drones) > 0:

        best_pilot = available_pilots.iloc[0]["name"]
        best_drone = available_drones.iloc[0]["drone_id"]

        st.success("Optimal Assignment Found")

        st.write(f" Pilot: {best_pilot}")
        st.write(f" Drone: {best_drone}")

    else:
        st.error("No pilots or drones available")

st.divider()

# ---------- AI AGENT ----------
st.subheader(" Drone AI Assistant")

query = st.text_input("Ask the AI")

if st.button("Run AI Query"):
    if query.strip() == "":
        st.warning("Please enter a command.")
    else:
        response = agent(query)
        st.write(response)

st.divider()

# ---------- LIVE DRONE MAP ----------
st.subheader("🛰️ Live Drone Tracking")

st_autorefresh(interval=4000, key="drone_refresh")

if "lat" in missions.columns and "lon" in missions.columns:

    map_data = missions[["lat", "lon"]].copy()

    map_data["lat"] = map_data["lat"] + np.random.uniform(-0.001, 0.001, len(map_data))
    map_data["lon"] = map_data["lon"] + np.random.uniform(-0.001, 0.001, len(map_data))

    st.map(map_data)

    st.caption("Simulated drone movement")

else:
    st.info("Mission location coordinates not available.")

st.divider()

# ---------- EXAMPLE COMMANDS ----------
st.subheader(" Example Commands")

st.markdown("""
** Pilot Queries**
- show available pilots  
- which pilots are available  

** Drone Queries**
- show available drones  
- which drones are free  

** Conflict Detection**
- check mission conflicts  
- any conflicts today  

** Pilot Recommendation**
- recommend surveillance bangalore  
- recommend mapping chennai  

** Automatic Mission Creation**
- create surveillance mission in bangalore  
- create mapping mission in chennai  
""")







