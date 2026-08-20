import random

lanes = [0, 1, 2]

current_lane = 1
destination = 10
position = 0

print("Autonomous Vehicle Lane Changing")

while position < destination:

    slow_car_ahead = random.choice([True, False])

    if slow_car_ahead:

        possible_lanes = [lane for lane in lanes if lane != current_lane]

        new_lane = random.choice(possible_lanes)

        print(
            "Slow vehicle detected!",
            "Changing from lane",
            current_lane,
            "to lane",
            new_lane
        )

        current_lane = new_lane

    else:
        print("Driving in lane", current_lane)

    position += 1

print("\nDestination reached successfully!")