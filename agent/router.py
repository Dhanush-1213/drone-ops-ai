from agent.roster import available_pilots
from agent.drones import available_drones
from agent.conflicts import detect_double_booking
from agent.matcher import recommend_pilots
from agent.assignment import create_mission


def agent(query):

    query = query.lower()

    if "pilot" in query and "available" in query:
        return available_pilots()

    if "drone" in query and "available" in query:
        return available_drones()

    if "conflict" in query:
        return detect_double_booking()

    if "recommend" in query:

        words = query.split()

        skills = ["surveillance", "mapping", "delivery"]
        locations = ["bangalore", "chennai", "mumbai", "hyderabad"]

        skill = None
        location = None

        for w in words:
            if w in skills:
                skill = w

            if w in locations:
                location = w

        if skill and location:
            return recommend_pilots(skill, location)

    if "create" in query and "mission" in query:

        words = query.split()

        skills = ["surveillance", "mapping", "delivery"]
        locations = ["bangalore", "chennai", "mumbai", "hyderabad"]

        skill = None
        location = None

        for w in words:
            if w in skills:
                skill = w

            if w in locations:
                location = w

        if skill and location:
            return create_mission(skill, location)

        return "Please specify mission type and location"

    return "Command not recognized"