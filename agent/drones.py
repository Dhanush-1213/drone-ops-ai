import pandas as pd

def get_drones():

    return pd.read_csv("data/drone_fleet.csv")


def available_drones():

    drones = get_drones()

    return drones[drones["status"] == "Available"]