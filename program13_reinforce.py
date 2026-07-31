import numpy as np

gamma = 0.99

rewards = [1, 1, 1, 10]

returns = []

G = 0

for reward in reversed(rewards):

    G = reward + gamma * G

    returns.insert(0, G)

print("Rewards")

print(rewards)

print("Discounted Returns")

print(returns)