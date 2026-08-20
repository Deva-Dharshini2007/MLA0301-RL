states = ["Shelf", "Pickup", "Drop", "Done"]

actions = {
    "Shelf": "Move to Pickup",
    "Pickup": "Pick Item",
    "Drop": "Drop Item"
}

transitions = {
    "Shelf": "Pickup",
    "Pickup": "Drop",
    "Drop": "Done"
}

rewards = {
    "Shelf": 0,
    "Pickup": 20,
    "Drop": 30,
    "Done": 100
}

state = "Shelf"

while state != "Done":
    print("Current State:", state)

    action = actions[state]
    print("Action:", action)

    state = transitions[state]

print("Final State:", state)
print("Reward:", rewards[state])