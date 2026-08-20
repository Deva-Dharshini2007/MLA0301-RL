import numpy as np
import random
import matplotlib.pyplot as plt

prices = [100]

for _ in range(100):
    prices.append(prices[-1] + random.uniform(-5, 5))

balance = 1000
shares = 0

portfolio_values = []

for i in range(len(prices)):

    action = random.choice(["BUY", "SELL", "HOLD"])

    if action == "BUY" and balance >= prices[i]:

        balance -= prices[i]
        shares += 1

    elif action == "SELL" and shares > 0:

        balance += prices[i]
        shares -= 1

    portfolio = balance + shares * prices[i]

    portfolio_values.append(portfolio)

print("Final Portfolio Value:", round(portfolio_values[-1], 2))

plt.figure(figsize=(8, 5))
plt.plot(portfolio_values)

plt.title("REINFORCE Trading Agent Performance")
plt.xlabel("Trading Step")
plt.ylabel("Portfolio Value")

plt.grid()
plt.show()