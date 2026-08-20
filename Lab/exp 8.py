import random

states = ["Dirty", "Clean"]

returns = {"Dirty": [], "Clean": []}

values = {"Dirty": 0, "Clean": 0}

episodes = 100

for episode in range(episodes):

    state = random.choice(states)

    reward = 10 if state == "Clean" else -5

    returns[state].append(reward)

for state in states:

    values[state] = sum(returns[state]) / len(returns[state])

print("Monte Carlo State Values")

for state in values:
    print(state, ":", values[state])
    