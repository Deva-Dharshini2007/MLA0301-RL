import random

road = [
    "Start",
    "Straight Road",
    "Traffic Light",
    "Intersection",
    "Destination"
]

position = 0

print("Autonomous Car Navigation\n")

while position < len(road) - 1:

    current_location = road[position]

    print("Current Location:", current_location)

    if current_location == "Traffic Light":

        light = random.choice(["RED", "GREEN"])

        print("Traffic Signal:", light)

        if light == "RED":
            print("Car stops")

        else:
            print("Car moves")

            position += 1

    elif current_location == "Intersection":

        print("Checking road safety...")
        print("Turning towards destination")

        position += 1

    else:

        print("Moving forward")

        position += 1

print("\nDestination reached safely!")