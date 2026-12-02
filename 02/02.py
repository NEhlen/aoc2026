import os

use_test_input = False
if use_test_input:
    with open(os.path.join(os.path.dirname(__file__), "test_input.txt")) as f:
        instructions = f.read().strip()
else:
    with open(os.path.join(os.path.dirname(__file__), "input.txt")) as f:
        instructions = f.read().strip()

unit_cell = "roygbv"


class Crystal:
    def __init__(self):
        self.unit_cell = unit_cell
        self.shift = 0
        self.cursor = 0

    def move_cursor_to(self, color):
        try:
            if color in self.unit_cell[(self.cursor + 1) :]:
                self.cursor = self.unit_cell.index(color, self.cursor + 1)
            else:
                self.shift += 1
                self.cursor = self.unit_cell.index(color)
        except ValueError:
            raise ValueError(f"Color '{color}' not found in unit cell")

    def run_through_instructions(self, instructions):
        for color in instructions:
            self.move_cursor_to(color)
            # print(f"Cursor: {self.cursor}, Shift: {self.shift}")
        absolute_position = self.shift * len(self.unit_cell) + self.cursor
        return absolute_position


crystal = Crystal()
absolute_position = crystal.run_through_instructions(instructions)
print(f"Absolute Position: {absolute_position}")

# the optimal order when starting from color "r" is fixed and easy:
optimal_order_B = "rvbgyo"
count_colors = {color: instructions.count(color) for color in optimal_order_B}
# we reorder the instructions according to the optimal order
reordered_instructions = "".join(color * count_colors[color] for color in order_B)

# we then run the crystal simulation with the reordered instructions
crystal_reordered = Crystal()
absolute_position_reordered = crystal_reordered.run_through_instructions(
    reordered_instructions
)
print(f"Absolute Position Reordered: {absolute_position_reordered}")
