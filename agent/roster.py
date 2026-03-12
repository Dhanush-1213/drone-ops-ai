import pandas as pd

def get_pilots():

    return pd.read_csv("data/pilot_roster.csv")


def available_pilots():

    pilots = get_pilots()

    return pilots[pilots["status"] == "Available"]