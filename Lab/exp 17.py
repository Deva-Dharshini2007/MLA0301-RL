import random

tasks = ["Clean Room", "Pick Object", "Deliver Object"]

print("Hierarchical Reinforcement Learning")
print("--------------------------------")

for episode in range(10):

    print("\nEpisode", episode + 1)

    # High-level controller selects task
    selected_task = random.choice(tasks)

    print("High-Level Task:", selected_task)

    # Low-level controller performs actions
    if selected_task == "Clean Room":
        actions = ["Move to room", "Find dirt", "Clean"]

    elif selected_task == "Pick Object":
        actions = ["Move to object", "Detect object", "Pick object"]

    else:
        actions = ["Move to destination", "Carry object", "Place object"]

    for action in actions:
        print("   ->", action)

print("\nRobot completed hierarchical tasks successfully!")