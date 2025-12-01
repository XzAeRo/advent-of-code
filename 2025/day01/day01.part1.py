#!/usr/bin/env python3.12

# Advent of Code 2025 - Day 1: Secret Entrance
# Description Available in README.md

# example input
example_input = """L68
L30
R48
L5
R60
L55
L1
L99
R14
L82"""

# static dial settings
DIAL_INIT = 50
DIAL_START = 0
DIAL_END = 99

def get_input_as_array():
    """Reads the input file and returns it as a list of strings, one per line."""
    with open("2025/day01/input") as f:
        return f.read().strip().split("\n")

def get_example_input_as_array():
    """Returns the example input as a list of strings, one per line."""
    return example_input.strip().split("\n")

def turn_dial(current_position: int, direction: str, steps: int) -> int:
    """Turns the dial using the direction provided and returns the new position.

    Args:
        current_position (int): Current position of the dial.
        direction (str): Direction to turn the dial ('L' for left, 'R' for right).
        steps (int): Number of steps to turn the dial.
    """
    if direction == 'L':
        new_position = (current_position - steps) % (DIAL_END + 1)
    elif direction == 'R':
        new_position = (current_position + steps) % (DIAL_END + 1)
    else:
        raise ValueError("Direction must be 'L' or 'R'")
    return new_position

if __name__ == "__main__":
    current_position = DIAL_INIT
    password_count = 0
    print(f"Dial starts at: {current_position}")

    ## change to example input for testing
    input_data = get_input_as_array()

    for line in input_data:
        # split the line into direction and steps
        direction = line[0]
        steps = int(line[1:])

        # turn the dial and update the current position
        current_position = turn_dial(current_position, direction, steps)
        print(f"The dial is rotated {direction}{steps} to point at {current_position}")

        # check if the dial points at 0
        if current_position == 0:
            password_count += 1

    print(f"\nThe dial points at 0 a total of {password_count} times.")