<h1 align="center"> Drone Operations AI Dashboard</h1>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.11-0A66C2?style=for-the-badge&logo=python&logoColor=white"/>
  <img src="https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white"/>
  <img src="https://img.shields.io/badge/AI-Agent-121212?style=for-the-badge&logo=openai&logoColor=white"/>
  <img src="https://img.shields.io/badge/Status-Active-22c55e?style=for-the-badge"/>
</p>

<p align="center">
  An AI-powered drone fleet management system built with <b>Python</b>, <b>Streamlit</b>, and a modular <b>rule-based AI agent</b>.  
  Manage missions, assign pilots, detect conflicts, and monitor your fleet — all through an interactive dark dashboard.
</p>
---
 
##  Features
 
| Module | Description |
|---|---|
| 🤖 **AI Assistant** | Natural-language command interface to query pilots, drones, and missions |
| 🚁 **Fleet Monitor** | Real-time drone status panel with battery level and availability tracking |
| 📋 **Mission Management** | Create and assign missions with automatic pilot and drone matching |
| ⚠️ **Conflict Detection** | Detects double-booked pilots and drones across overlapping mission windows |
| 📊 **Analytics Dashboard** | Visual breakdown of missions by location and pilot experience |
| 🚨 **Alert System** | Instant warnings for low battery drones and scheduling conflicts |
| 🛰️ **Live Tracking** | Simulated real-time drone map with auto-refresh every 4 seconds |
| 🌙 **Dark Command Center UI** | Professional control-center aesthetic built with custom Streamlit CSS |
 
---
 
##  Architecture
 
```
drone-ops-ai/
│
├── agent/
│   ├── router.py        # NL command parser and AI agent dispatcher
│   ├── matcher.py       # Pilot scoring and recommendation engine
│   ├── assignment.py    # Mission creation and auto-assignment logic
│   ├── conflicts.py     # Double-booking detection (pilot + drone)
│   ├── roster.py        # Pilot data access layer
│   ├── drones.py        # Drone data access layer
│   └── missions.py      # Mission data access layer
│
├── data/
│   ├── pilot_roster.csv   # Pilot profiles (skills, location, experience)
│   ├── drone_fleet.csv    # Drone inventory (type, battery, status)
│   └── missions.csv       # Mission log (assignments, times, coordinates)
│
├── app.py               # Streamlit dashboard entry point
├── requirements.txt
└── README.md
```
 
### How the AI Agent Works
 
The `router.py` module parses natural-language queries using keyword matching and dispatches to the appropriate agent function:
 
- **Keyword → Action mapping** (e.g. `"available" + "pilot"` → `available_pilots()`)
- **Pilot recommendation** uses a scoring algorithm: +30 points for location match, +5 points per year of experience
- **Mission creation** chains recommendation → drone availability → returns a structured assignment dict
- **Conflict detection** runs an O(n²) pairwise check on mission time windows for shared pilots or drones
 
---
 
##  Installation
 
**1. Clone the repository**
```bash
git clone https://github.com/YOUR_USERNAME/drone-ops-ai.git
cd drone-ops-ai
```
 
**2. Create and activate a virtual environment**
 
```bash
# Create
python -m venv venv
 
# Activate — macOS/Linux
source venv/bin/activate
 
# Activate — Windows
venv\Scripts\activate
```
 
**3. Install dependencies**
```bash
pip install -r requirements.txt
```
 
---
 
##  Running the App
 
```bash
streamlit run app.py
```
 
Open your browser at `http://localhost:8501`
 
---
 
##  AI Command Reference
 
The natural-language assistant supports the following command patterns:
 
### Pilot Queries
```
show available pilots
which pilots are available
```
 
### Drone Queries
```
show available drones
which drones are free
```
 
### Pilot Recommendations
```
recommend surveillance bangalore
recommend mapping chennai
```
> Returns top 3 pilots ranked by skill match + location proximity + experience.
 
### Mission Creation
```
create surveillance mission in bangalore
create mapping mission in mumbai
```
> Auto-assigns the best available pilot and drone, returns a mission summary.
 
### Conflict Detection
```
check mission conflicts
any conflicts today
```
> Scans all active missions for overlapping time windows with shared pilots or drones.
 
---
 
##  Sample Data
 
**Pilots** (`data/pilot_roster.csv`)
 
| Name | Skills | Location | Experience | Status |
|---|---|---|---|---|
| Rahul | Surveillance | Bangalore | 5 yrs | Available |
| Arjun | Mapping | Chennai | 3 yrs | Available |
| Meera | Surveillance | Hyderabad | 6 yrs | Unavailable |
| Vikram | Delivery | Bangalore | 4 yrs | Available |
| Anita | Mapping | Mumbai | 2 yrs | Available |
 
**Drones** (`data/drone_fleet.csv`)
 
| Drone ID | Type | Location | Battery | Status |
|---|---|---|---|---|
| DR001 | Surveillance | Bangalore | 80% | Available |
| DR002 | Delivery | Chennai | 65% | Available |
| DR003 | Mapping | Hyderabad | 40% | Unavailable |
| DR004 | Surveillance | Bangalore | 90% | Available |
 
---
 
##  Tech Stack
 
<p align="left">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python"/>
  <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Streamlit"/>
  <img src="https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white" alt="Pandas"/>
  <img src="https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white" alt="NumPy"/>
  <img src="https://img.shields.io/badge/CSV-Data-217346?style=for-the-badge&logo=files&logoColor=white" alt="CSV Data"/>
</p>
 
| Technology | Role |
|---|---|
| **Python 3.x** | Core language |
| **Streamlit** | Dashboard framework & UI |
| **Pandas** | Data loading and manipulation |
| **NumPy** | Simulated drone telemetry jitter |
| **streamlit-autorefresh** | Live map auto-refresh (4s interval) |
 
---
 
##  Roadmap
 
- [ ] Real drone telemetry via MAVLink or DroneKit
- [ ] GPS-based route optimization
- [ ] ML model for pilot-mission fit scoring
- [ ] Weather-aware mission planning
- [ ] Multi-city fleet simulation with region clustering
- [ ] Mission history log and exportable reports
- [ ] Role-based access (admin / operator / viewer)
 
---
 
##  Author
 
**Dhanush K**  
B.E. Computer Science (AI & ML)  
PES University, Bangalore
 
---

 
⭐ If this project helped you, give it a star on GitHub!
