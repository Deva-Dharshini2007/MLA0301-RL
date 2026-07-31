import random

rooms = ["Kitchen", "Living Room", "Bedroom", "Charging"]

state = "Kitchen"

for episode in range(10):

    action = random.choice(["Move", "Charge"])

    if action == "Move":
        state = random.choice(rooms[:-1])
        reward = 10
    else:
        state = "Charging"
        reward = 5

    print("Episode:", episode + 1)
    print("State:", state)
    print("Action:", action)
    print("Reward:", reward)
    print("----------------------")