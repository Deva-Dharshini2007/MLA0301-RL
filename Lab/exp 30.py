import numpy as np
import random

# State:
# 0 = Safe
# 1 = Obstacle

# Actions:
# 0 = Slow Down
# 1 = Move Forward

q_table = np.zeros((2, 2))

alpha = 0.1
gamma = 0.9
epsilon = 0.2

episodes = 1000

for episode in range(episodes):

    state = random.randint(0, 1)

    if random.random() < epsilon:

        action = random.randint(0, 1)

    else:

        action = np.argmax(q_table[state])

    # Reward

    if state == 0 and action == 1:

        reward = 10

    elif state == 1 and action == 0:

        reward = 10

    else:

        reward = -10

    next_state = random.randint(0, 1)

    q_table[state, action] += alpha * (

        reward
        + gamma * np.max(q_table[next_state])
        - q_table[state, action]
    )


print("Training Completed!")

print("\nQ Table:")

print(q_table)


print("\nLearned Driving Policy:")

for state in range(2):

    action = np.argmax(q_table[state])

    if action == 0:
        decision = "SLOW DOWN"

    else:
        decision = "MOVE FORWARD"

    if state == 0:
        print("Safe Road ->", decision)

    else:
        print("Obstacle ->", decision)