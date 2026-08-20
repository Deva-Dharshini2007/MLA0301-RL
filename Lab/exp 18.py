import numpy as np
import matplotlib.pyplot as plt

tasks = ["Welding", "Assembly", "Painting", "Inspection"]

learning_speed = []
performance = []

for i, task in enumerate(tasks):

    # Meta-learning gives better initial knowledge
    steps_needed = 20 - i * 4

    accuracy = 70 + i * 7

    learning_speed.append(steps_needed)
    performance.append(accuracy)

    print(task)
    print("Steps needed to learn:", steps_needed)
    print("Performance:", accuracy, "%\n")

plt.figure(figsize=(8, 5))
plt.bar(tasks, learning_speed)
plt.title("Meta-RL Learning Speed")
plt.ylabel("Steps Required")
plt.show()

plt.figure(figsize=(8, 5))
plt.plot(tasks, performance, marker="o")
plt.title("Meta-RL Task Performance")
plt.ylabel("Performance (%)")
plt.grid()
plt.show()