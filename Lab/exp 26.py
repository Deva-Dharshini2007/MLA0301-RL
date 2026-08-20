import random
import numpy as np
import matplotlib.pyplot as plt

prices = [10, 15, 20]

purchase_probability = [
    0.8,
    0.6,
    0.4
]

steps = 500

revenue_history = []

total_revenue = 0

for step in range(steps):

    # Simple exploration
    price_index = random.randint(0, 2)

    price = prices[price_index]

    bought = random.random() < purchase_probability[price_index]

    if bought:
        total_revenue += price

    revenue_history.append(total_revenue)

print("Final Revenue:", total_revenue)

plt.plot(revenue_history)

plt.title("Dynamic Pricing Revenue")
plt.xlabel("Pricing Decision")
plt.ylabel("Total Revenue")

plt.grid()
plt.show()