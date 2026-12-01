from aocd.models import Puzzle


def parse(data):
    plants = []
    rows = data.split()
    for row_index in range(len(rows)):
        for col_index in range(len(rows[0])):
            keys = list(map(lambda x: x[0], plants))
            key = rows[row_index][col_index]
            if keys.count(key) > 0:
                key_index = keys.index(key)
                plants[key_index][1].append((row_index, col_index))
            else:
                plants.append((key, [(row_index, col_index)]))

    return plants


def part1(data):
    """Solve part 1."""
    number_sum = 0
    for plant in data:
        print(plant)

    return number_sum


def part2(data):
    """Solve part 2."""
    number_sum = 0

    return number_sum


def solve(puzzle_data):
    """Solve the puzzle for the given input."""
    data = parse(puzzle_data)
    solution1 = part1(data)
    solution2 = part2(data)

    return solution1, solution2


def test():
    test1_data = parse("""RRRRIICCFF
RRRRIICCCF
VVRRRCCFFF
VVRCCCJFFF
VVVVCJJCFE
VVIVCCJJEE
VVIIICJJEE
MIIIIIJJEE
MIIISIJEEE
MMMISSJEEE""")
    solution1 = part1(test1_data)
    if solution1 == int(puzzle.examples[0].answer_a):
        print("TEST 1: YES!")
    else:
        print("was {} should have been {}".format(solution1, puzzle.examples[0].answer_a))

    test2_data = parse("")
    solution2 = part2(test2_data)
    if solution2 == int(31):
        print("TEST 2: YES!")
    else:
        print("was {} should have been {}".format(solution2, 31))


if __name__ == "__main__":
    puzzle = Puzzle(year=2024, day=12)
    print(puzzle.examples)
    test()

    puzzle_input = puzzle.input_data
    solutions = solve(puzzle_input)
    print("\n".join(str(solution) for solution in solutions))

