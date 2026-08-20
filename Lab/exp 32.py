import numpy as np
import torch
import torch.nn as nn
import torch.optim as optim
import random

GRID_SIZE = 5

actions = 4


class DuelingDQN(nn.Module):

    def __init__(self):

        super(DuelingDQN, self).__init__()

        self.feature = nn.Sequential(
            nn.Linear(2, 64),
            nn.ReLU()
        )

        self.value_stream = nn.Sequential(
            nn.Linear(64, 32),
            nn.ReLU(),
            nn.Linear(32, 1)
        )

        self.advantage_stream = nn.Sequential(
            nn.Linear(64, 32),
            nn.ReLU(),
            nn.Linear(32, actions)
        )

    def forward(self, x):

        features = self.feature(x)

        value = self.value_stream(features)

        advantage = self.advantage_stream(features)

        q_values = value + (
            advantage -
            advantage.mean(dim=1, keepdim=True)
        )

        return q_values


model = DuelingDQN()

optimizer = optim.Adam(
    model.parameters(),
    lr=0.001
)

loss_function = nn.MSELoss()


def move(state, action):

    row, col = state

    if action == 0:
        row -= 1

    elif action == 1:
        row += 1

    elif action == 2:
        col -= 1

    elif action == 3:
        col += 1

    row = max(0, min(GRID_SIZE - 1, row))
    col = max(0, min(GRID_SIZE - 1, col))

    return (row, col)


goal = (4, 4)

episodes = 500

for episode in range(episodes):

    state = (0, 0)

    total_reward = 0

    for step in range(50):

        state_tensor = torch.FloatTensor(
            [[state[0], state[1]]]
        )

        if random.random() < 0.2:

            action = random.randint(0, 3)

        else:

            with torch.no_grad():

                action = torch.argmax(
                    model(state_tensor)
                ).item()

        next_state = move(state, action)

        reward = -1

        if next_state == goal:
            reward = 100

        next_tensor = torch.FloatTensor(
            [[next_state[0], next_state[1]]]
        )

        q_values = model(state_tensor)

        with torch.no_grad():

            target = reward + 0.9 * torch.max(
                model(next_tensor)
            )

        target_q = q_values.clone()

        target_q[0][action] = target

        loss = loss_function(
            q_values,
            target_q
        )

        optimizer.zero_grad()

        loss.backward()

        optimizer.step()

        state = next_state

        total_reward += reward

        if state == goal:
            break


print("Dueling DQN Training Completed!")

# Test agent

state = (0, 0)

path = [state]

for _ in range(20):

    state_tensor = torch.FloatTensor(
        [[state[0], state[1]]]
    )

    with torch.no_grad():

        action = torch.argmax(
            model(state_tensor)
        ).item()

    state = move(state, action)

    path.append(state)

    if state == goal:
        break


print("Optimal Path:")
print(path)