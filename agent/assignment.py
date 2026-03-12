from agent.matcher import recommend_pilots
from agent.drones import available_drones


def create_mission(skill, location):

    pilots = recommend_pilots(skill, location)
    drones = available_drones()

    if not pilots:
        return "No pilot available"

    if drones.empty:
        return "No drone available"

    pilot = pilots[0][0]
    drone = drones.iloc[0]["drone_id"]

    mission = {
        "pilot": pilot,
        "drone": drone,
        "location": location,
        "skill": skill,
        "status": "Assigned"
    }

    return mission