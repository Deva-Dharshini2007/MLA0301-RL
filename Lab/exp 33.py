import random
import matplotlib.pyplot as plt

resources = 50
units = 0
enemy_strength = 10

history = []

for step in range(30):

    # Continuous decision between 0 and 1
    action = random.uniform(0, 1)

    # High action = gather resources
    # Low action = build units

    if action > 0.5:

        gathered = random.randint(5, 15)

        resources += gathered

        decision = "Gather Resources"

    else:

        if resources >= 10:

            resources -= 10
            units += 1

            decision = "Build Unit"

        else:

            decision = "Wait"

    # Enemy attack
    if random.random() < 0.2:

        enemy_strength -= units * 0.2

    history.append(resources)

    print(
        "Step:", step + 1,
        "| Decision:", decision,
        "| Resources:", resources,
        "| Units:", units
    )


print("\nFinal Resources:", resources)
print("Final Units:", units)

if units >= enemy_strength:
    print("Opponent Defeated!")
else:
    print("Need More Units!")

plt.plot(history)

plt.title("DDPG Strategy Game Resource Management")

plt.xlabel("Step")
plt.ylabel("Resources")

plt.grid()

plt.show()