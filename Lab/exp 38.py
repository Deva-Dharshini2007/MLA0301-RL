import random

locations = [
    "A",
    "B",
    "C",
    "D"
]

goal = "D"

belief = {

    "A": 0.4,
    "B": 0.3,
    "C": 0.2,
    "D": 0.1

}


print("Initial Belief State:")

print(belief)


current_location = "A"


for step in range(10):

    print(
        "\nStep:",
        step + 1
    )

    print(
        "Robot believed location:",
        max(
            belief,
            key=belief.get
        )
    )

    # Partial sensor observation

    observation = random.choice(
        locations
    )

    print(
        "Sensor Observation:",
        observation
    )

    # Update belief

    for location in belief:

        if location == observation:

            belief[location] *= 1.5

        else:

            belief[location] *= 0.8

    # Normalize belief

    total = sum(
        belief.values()
    )

    for location in belief:

        belief[location] /= total


    print(
        "Updated Belief:",
        {
            key: round(value, 2)
            for key, value in belief.items()
        }
    )

    # Move forward

    current_index = locations.index(
        current_location
    )

    if current_index < len(locations) - 1:

        current_location = locations[
            current_index + 1
        ]

    print(
        "Actual Robot Location:",
        current_location
    )

    if current_location == goal:

        print(
            "\nGoal Reached Successfully!"
        )

        break