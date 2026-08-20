import random
import matplotlib.pyplot as plt

# Student knowledge level

knowledge = 50

performance = []


for episode in range(50):

    # RL agent selects difficulty

    action = random.choice([
        "EASY",
        "MEDIUM",
        "HARD"
    ])


    if action == "EASY":

        improvement = random.randint(
            1,
            3
        )

    elif action == "MEDIUM":

        improvement = random.randint(
            2,
            6
        )

    else:

        # Hard task may improve
        # or reduce performance

        improvement = random.randint(
            -2,
            8
        )


    knowledge += improvement

    knowledge = max(
        0,
        min(100, knowledge)
    )

    performance.append(
        knowledge
    )


    print(
        "Episode:",
        episode + 1,
        "| Content:",
        action,
        "| Student Knowledge:",
        knowledge
    )


print(
    "\nFinal Student Knowledge:",
    knowledge
)


plt.plot(
    performance,
    marker="o"
)

plt.title(
    "Personalized Learning using Reinforcement Learning"
)

plt.xlabel(
    "Learning Episode"
)

plt.ylabel(
    "Student Knowledge Level"
)

plt.grid()

plt.show()