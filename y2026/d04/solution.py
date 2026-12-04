from aocd.models import Puzzle



def parse(data):
    return data.split("\n"), data.replace("\n", "")

def check_instruction(length, barcode):
    can_be_instruction = True
    instructions = [None] * length
    # Go through the barcode colour by colour
    for j in range(len(barcode)):
        index_in_instructions = j % length
        colour = barcode[j]
        # If colour is nonreadable do nothing, and move to next colour
        if colour == "?":
            continue
        # If place in instruction is not set, set the current colour to that
        elif instructions[index_in_instructions] is None:
            instructions[index_in_instructions] = colour
        # If place in instruction is already set, but don't match current colour this cannot be the instruction
        elif instructions[index_in_instructions] != colour:
            can_be_instruction = False
            break
        # else place in instruction is set, and it corresponds to current colour -> move to next colour

    # When reaching end, can_be_instruction tells if the instruction can be used or not
    return can_be_instruction


def part1(data):
    """Solve part 1."""
    sum_instructions = 0
    for barcode in data:
        for i in range(1, len(barcode) + 1):
            if check_instruction(i, barcode):
                sum_instructions += i
                break


    return sum_instructions

def part2(data):
    """Solve part 2."""
    for i in range(1, len(data) + 1):
        if check_instruction(i, data):
            return i
    return None


def solve(puzzle_data):
    """Solve the puzzle for the given input."""
    data = parse(puzzle_data)
    solution1 = part1(data[0])
    solution2 = part2(data[1])

    return solution1, solution2


def test():
    test1_data = parse(puzzle.examples[0].input_data)[0]
    solution1 = part1(test1_data)
    if solution1 == int(puzzle.examples[0].answer_a):
        print("TEST 1: YES!")
    else:
        print("was {} should have been {}".format(solution1, puzzle.examples[0].answer_a))

    test2_data = "rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r"
    solution2 = part2(test2_data)
    if solution2 == int(puzzle.examples[0].answer_a):
        print("TEST 2: YES!")
    else:
        print("was {} should have been {}".format(solution2, puzzle.examples[0].answer_a))


if __name__ == "__main__":
    puzzle = Puzzle(year=2026, day=4)
    print(puzzle.examples)
    test()

    puzzle_input = puzzle.input_data
    solutions = solve(puzzle_input)
    print("\n".join(str(solution) for solution in solutions))