from aocd.models import Puzzle



def parse(data):

    return data


def part1(data):
    """Solve part 1."""
    return 0

def part2(data):
    """Solve part 2."""

    return 0


def solve(puzzle_data):
    """Solve the puzzle for the given input."""
    data = parse(puzzle_data)
    solution1 = part1(data)
    solution2 = part2(data)

    return solution1, solution2


def test():
    test1_data = parse(puzzle.examples[0].input_data)
    solution1 = part1(test1_data)
    if solution1 == int(puzzle.examples[0].answer_a):
        print("TEST 1: YES!")
    else:
        print("was {} should have been {}".format(solution1, puzzle.examples[0].answer_a))

    #test2_data = parse(puzzle.examples[0].input_data)
    #solution2 = part2(test2_data)
    #if solution2 == int(puzzle.examples[0].answer_b):
    #    print("TEST 2: YES!")
    #else:
    #    print("was {} should have been {}".format(solution2, puzzle.examples[0].answer_b))


if __name__ == "__main__":
    puzzle = Puzzle(year=2026, day=6)
    print(puzzle.examples)
    test()

    puzzle_input = puzzle.input_data
    solutions = solve(puzzle_input)
    print("\n".join(str(solution) for solution in solutions))