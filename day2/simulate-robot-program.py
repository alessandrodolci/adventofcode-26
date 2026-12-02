from functools import cmp_to_key
import os


def get_distance(current_position: str, next_position: str) -> int:
    WAYPOINTS = "roygbv"

    distance = WAYPOINTS.index(next_position) - WAYPOINTS.index(current_position)
    return len(WAYPOINTS) if distance == 0 else distance % len(WAYPOINTS)


def get_total_robot_distance(instructions: str) -> int:
    total_distance = 0
    current_position = "r"
    for instruction in instructions:
        total_distance += get_distance(current_position, instruction)
        current_position = instruction

    return total_distance


# I feel like this is a bit dumb, I know some prettier,
# probably purely functional solution exists for this
def get_rearranged_robot_distance(instructions: str) -> int:
    total_distance = 0
    current_position = "r"
    while instructions:
        rearranged_instructions = sorted(
            instructions, key=lambda i: get_distance(current_position, i), reverse=True
        )
        instruction = rearranged_instructions.pop(0)
        total_distance += get_distance(current_position, instruction)
        current_position = instruction
        instructions = "".join(rearranged_instructions)

    return total_distance


with open(
    os.path.join(os.path.dirname(__file__), "input", "input.txt"), "r"
) as input_file:
    instructions = input_file.readline().strip()

    robot_distance = get_total_robot_distance(instructions)
    print("The distance traveled by the robot is {}".format(robot_distance))

    rearranged_robot_distance = get_rearranged_robot_distance(instructions)
    print(
        "The distance traveled by the robot after rearranging its program is {}".format(
            rearranged_robot_distance
        )
    )
