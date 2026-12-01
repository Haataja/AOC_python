from aocd.models import Puzzle

def parse(data):
    return data.split("\n")

def part1(data, reverse):
    """Solve part 1."""
    uniques = set(data)
    print(data)
    print(uniques)
    counts = {}
    for unique in uniques:
        count = data.count(unique)
        counts[unique] = count

    sorted_map = {k: v for k, v in sorted(counts.items(), key=lambda item: item[1], reverse=reverse)}
    keys = list(sorted_map.keys())
    return int(keys[0]) * int(keys[1]) * int(keys[2])



def part2(data):
    """Solve part 2."""
    return part1(data, reverse=False)


def solve(puzzle_input):
    """Solve the puzzle for the given input."""
    data = parse(puzzle_input)
    solution1 = part1(data, True)
    solution2 = part2(data)

    return solution1, solution2


if __name__ == "__main__":
    puzzle = Puzzle(year=2026, day=1)
    print(puzzle.examples[0])
    print(puzzle.examples[0].answer_a)
    puzzle_input = puzzle.examples[0].input_data # puzzle.input_data
    solutions = solve(puzzle_input)
    print("\n".join(str(solution) for solution in solutions))

    if solutions[0] == int(puzzle.examples[0].answer_a):
        print("A WENT RIGHT!")
    else:
        print("A went wrong! " + puzzle.examples[0].answer_a)

    if solutions[1] == int(puzzle.examples[0].answer_b):
        print("B WENT RIGHT!")
    else:
        print("B went wrong! " + puzzle.examples[0].answer_b)
