import random

states = ["Start", "Middle", "Winning", "Losing"]
actions = {
    "Start": ["Attack", "Defend"],
    "Middle": ["Attack", "Defend"],
    "Winning": [],
    "Losing": []
}

transitions = {
    ("Start", "Attack"): ("Middle", 0.8),
    ("Start", "Defend"): ("Start", 0.9),
    ("Middle", "Attack"): ("Winning", 0.7),
    ("Middle", "Defend"): ("Losing", 0.3),
}

rewards = {
    "Winning": 100,
    "Losing": -100,
    "Middle": 10,
    "Start": 0
}

state = "Start"

while state not in ["Winning", "Losing"]:
    print("Current State:", state)

    action = random.choice(actions[state])
    print("Action:", action)

    next_state, probability = transitions[(state, action)]

    if random.random() <= probability:
        state = next_state

print("Final State:", state)
print("Reward:", rewards[state])