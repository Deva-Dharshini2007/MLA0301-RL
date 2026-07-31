import numpy as np

states = ["A", "B", "C", "Goal"]

rewards = {
    "A": -1,
    "B": -2,
    "C": -1,
    "Goal": 100
}

gamma = 0.9

V = {
    "A": 0,
    "B": 0,
    "C": 0,
    "Goal": 100
}

transitions = {
    "A": ["B", "C"],
    "B": ["Goal"],
    "C": ["Goal"]
}

for i in range(10):
    new_V = V.copy()

    for state in ["A", "B", "C"]:

        values = []

        for next_state in transitions[state]:

            value = rewards[state] + gamma * V[next_state]
            values.append(value)

        new_V[state] = max(values)

    V = new_V

print("Optimal State Values")

for state in V:
    print(state, ":", round(V[state],2))