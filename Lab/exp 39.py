import random
import matplotlib.pyplot as plt

patients_waiting = 10

waiting_history = []

total_reward = 0


for step in range(50):

    # RL agent decision
    action = random.choice([
        "TREAT",
        "WAIT"
    ])

    if action == "TREAT":

        treated = random.randint(1, 3)

        patients_waiting = max(
            0,
            patients_waiting - treated
        )

        reward = 10 * treated

    else:

        reward = -5


    # New patients arrive

    new_patients = random.randint(0, 3)

    patients_waiting += new_patients


    total_reward += reward

    waiting_history.append(
        patients_waiting
    )


    print(
        "Step:", step + 1,
        "| Action:", action,
        "| Patients Waiting:",
        patients_waiting,
        "| Reward:", reward
    )


print(
    "\nTotal Reward:",
    total_reward
)


plt.plot(
    waiting_history
)

plt.title(
    "Healthcare Patient Management using RL"
)

plt.xlabel(
    "Time Step"
)

plt.ylabel(
    "Patients Waiting"
)

plt.grid()

plt.show()