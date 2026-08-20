import random

locations = ["Room A", "Room B", "Room C"]

# Initial belief probabilities
belief = {
    "Room A": 0.33,
    "Room B": 0.33,
    "Room C": 0.34
}

print("Initial Belief:")
print(belief)

for step in range(5):

    location = max(belief, key=belief.get)

    print("\nRobot searches:", location)

    found = random.choice([True, False])

    if found:
        print("Person FOUND!")

        break

    else:
        print("Person not found.")

        belief[location] = 0.05

        total = sum(belief.values())

        for room in belief:
            belief[room] /= total

        print("Updated Belief:", belief)