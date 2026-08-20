import random

agents = [
    "Agent 1",
    "Agent 2",
    "Agent 3"
]

# Main task
main_task = "Complete Warehouse Delivery"


# Hierarchical subtasks
subtasks = [

    "Find Package",

    "Pick Package",

    "Navigate to Destination",

    "Deliver Package"
]


print("MAXQ Hierarchical Task Decomposition")

print("\nMain Task:")
print(main_task)


for subtask in subtasks:

    agent = random.choice(agents)

    print(
        "\nAssigned Agent:",
        agent
    )

    print(
        "Subtask:",
        subtask
    )

    success = random.choice(
        [True, True, True, False]
    )

    if success:

        print("Status: Completed")

    else:

        print("Status: Failed - Retrying")

        print("Status: Completed")


print(
    "\nOverall Task Completed Successfully!"
)