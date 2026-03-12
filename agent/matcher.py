from agent.roster import get_pilots


def recommend_pilots(skill, location):

    pilots = get_pilots()

    candidates = pilots[
        (pilots["skills"].str.contains(skill, case=False)) &
        (pilots["status"] == "Available")
    ]

    ranked = []

    for _, pilot in candidates.iterrows():

        score = 0

        if pilot["location"].lower() == location.lower():
            score += 30

        score += pilot["experience_years"] * 5

        ranked.append((pilot["name"], score))

    ranked.sort(key=lambda x: x[1], reverse=True)

    return ranked[:3]