import random
import matplotlib.pyplot as plt

robots = ["Robot 1", "Robot 2", "Robot 3"]

tasks = [
    "Pick Package A",
    "Deliver Package B",
    "Move Package C",
    "Store Package D"
]

completed_tasks = []

for task in tasks:

    robot = random.choice(robots)

    print(robot, "assigned to:", task)

    completed_tasks.append(robot)

print("\nAll warehouse tasks completed!")

counts = [completed_tasks.count(robot) for robot in robots]

plt.figure(figsize=(7, 5))
plt.bar(robots, counts)

plt.title("Multi-Agent Task Allocation")
plt.xlabel("Robots")
plt.ylabel("Tasks Completed")

plt.show()