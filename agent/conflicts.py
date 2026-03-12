import pandas as pd
from agent.missions import get_missions


def detect_double_booking():

    missions = get_missions()

    missions["start_time"] = pd.to_datetime(missions["start_time"])
    missions["end_time"] = pd.to_datetime(missions["end_time"])

    conflicts = []

    for i in range(len(missions)):

        for j in range(i + 1, len(missions)):

            m1 = missions.iloc[i]
            m2 = missions.iloc[j]

            overlap = (
                m1["start_time"] < m2["end_time"] and
                m2["start_time"] < m1["end_time"]
            )

            if overlap:

                if m1["assigned_pilot"] == m2["assigned_pilot"]:
                    conflicts.append(
                        f"Pilot conflict: {m1['assigned_pilot']}"
                    )

                if m1["assigned_drone"] == m2["assigned_drone"]:
                    conflicts.append(
                        f"Drone conflict: {m1['assigned_drone']}"
                    )

    return conflicts