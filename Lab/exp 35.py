import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)

days = 100

# Simulated portfolio returns

conservative = np.random.normal(
    0.0005,
    0.005,
    days
)

balanced = np.random.normal(
    0.001,
    0.01,
    days
)

aggressive = np.random.normal(
    0.0015,
    0.02,
    days
)


def portfolio_value(returns):

    value = 10000

    values = []

    for r in returns:

        value = value * (1 + r)

        values.append(value)

    return values


conservative_values = portfolio_value(
    conservative
)

balanced_values = portfolio_value(
    balanced
)

aggressive_values = portfolio_value(
    aggressive
)


print("Final Portfolio Values")

print(
    "Conservative:",
    round(conservative_values[-1], 2)
)

print(
    "Balanced:",
    round(balanced_values[-1], 2)
)

print(
    "Aggressive:",
    round(aggressive_values[-1], 2)
)


plt.plot(
    conservative_values,
    label="Conservative"
)

plt.plot(
    balanced_values,
    label="Balanced"
)

plt.plot(
    aggressive_values,
    label="Aggressive"
)

plt.title(
    "Value Equivalence Portfolio Comparison"
)

plt.xlabel("Days")

plt.ylabel("Portfolio Value")

plt.legend()

plt.grid()

plt.show()