import random
import matplotlib.pyplot as plt

north_cars = 10
east_cars = 10

north_history = []
east_history = []

for step in range(30):

    # Give green signal to direction
    # with more waiting vehicles

    if north_cars >= east_cars:

        green_signal = "NORTH"

        north_cars = max(0, north_cars - 3)

    else:

        green_signal = "EAST"

        east_cars = max(0, east_cars - 3)

    # New cars arrive

    north_cars += random.randint(0, 2)
    east_cars += random.randint(0, 2)

    north_history.append(north_cars)
    east_history.append(east_cars)

    print(
        "Step:", step + 1,
        "| Green Signal:",
        green_signal,
        "| North:",
        north_cars,
        "| East:",
        east_cars
    )

plt.plot(north_history, label="North Vehicles")
plt.plot(east_history, label="East Vehicles")

plt.title("Dynamic Traffic Light Optimization")

plt.xlabel("Time Step")
plt.ylabel("Waiting Vehicles")

plt.legend()
plt.grid()

plt.show()