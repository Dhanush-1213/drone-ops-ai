# 🚁 Drone Operations AI Dashboard

An **AI-powered Drone Fleet Management Dashboard** built with **Python, Streamlit, and modular AI agents**.
The system helps manage **drone missions, pilot assignments, conflict detection, and real-time tracking** through an interactive dashboard and natural-language AI assistant.

---

## 📌 Features

### 🤖 AI Assistant

* Ask commands in natural language
* Example:

  * `show available pilots`
  * `recommend surveillance bangalore`
  * `create mapping mission in chennai`

### 🚁 Drone Fleet Monitoring

* Drone status panel
* Battery monitoring
* Active / Charging / Low battery alerts

### 📋 Mission Management

* Create new drone missions
* Automatic pilot and drone assignment
* AI mission optimization

### ⚠ Conflict Detection

* Detects **double booking of pilots**
* Prevents scheduling conflicts

### 📊 Analytics Dashboard

* Missions per location
* Pilot experience distribution
* System metrics overview

### 🚨 Alert System

* Low drone battery alerts
* Mission conflict alerts

### 🛰 Live Drone Tracking

* Simulated real-time drone map
* Auto-refresh every few seconds

### 🌙 Dark Command Center UI

* Professional dashboard theme
* Control-center style monitoring interface

---

## 🧠 Project Architecture

```text
drone-ops-ai/
│
├── agent/
│   ├── roster.py        # pilot management
│   ├── drones.py        # drone data
│   ├── missions.py      # mission data
│   ├── conflicts.py     # conflict detection
│   └── router.py        # AI command router
│
├── data/
│   ├── pilots.csv
│   ├── drones.csv
│   └── missions.csv
│
├── app.py               # Streamlit dashboard
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/drone-ops-ai.git
cd drone-ops-ai
```

Create virtual environment:

```bash
python -m venv venv
```

Activate environment:

Windows

```bash
venv\Scripts\activate
```

Mac/Linux

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Application

```bash
streamlit run app.py
```

Then open in browser:

```
http://localhost:8501
```

---

## 💡 Example AI Commands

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

### Mission Recommendations

```
recommend surveillance bangalore
recommend mapping chennai
```

### Mission Creation

```
create surveillance mission in bangalore
create mapping mission in chennai
```

### Conflict Detection

```
check mission conflicts
any conflicts today
```

---

## 🛠 Technologies Used

* Python
* Streamlit
* Pandas
* NumPy
* AI Agent Routing
* Data Visualization

---

## 📷 Dashboard Preview

Example sections:

* Fleet Metrics
* Drone Status Panel
* System Analytics
* Alert System
* Mission Creation
* AI Mission Optimizer
* AI Assistant
* Live Drone Map

---

## 🎯 Future Improvements

* Real drone telemetry integration
* GPS-based route planning
* ML-based pilot recommendation
* Weather-aware mission planning
* Multi-city drone fleet simulation

---

## 👨‍💻 Author

**Dhanush K**

CSE (AI & ML)
PES University – Bangalore

---

## ⭐ If you like this project

Give it a **star ⭐ on GitHub**.
