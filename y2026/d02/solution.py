from aocd.models import Puzzle



def parse(data):
    return data


def part1(data):
    """Solve part 1."""
    current = 0
    distance = 0
    ## r o y g b v
    # Distance between any colours?
    # 0 -> 1 = 1, 1 -> 4 = 3, 4 -> 4 = 6, 5 -> 4 = 6 - 1 = 5
    colours = ["r", "o", "y", "g", "b", "v"]
    for instruction in data:
        index = colours.index(instruction)
        if current == index:
            distance += 6
        elif current < index:
            distance += index - current
        elif current > index:
            distance += 6 - (current - index)
        current = index
    return distance

def part2(data):
    """Solve part 2."""
    colours = ["r", "o", "y", "g", "b", "v"]
    mapped_data = {}
    for colour in colours:
        mapped_data[colour] = data.count(colour)
    # remove r
    colours.pop(0)
    colours.reverse()

    distance = mapped_data.get("r") * 6
    mapped_data.pop("r")
    for colour in colours:
        if mapped_data.get(colour) != 0:
            distance += mapped_data.get(colour) * 6 - 1
            mapped_data.pop(colour)
        # checking if robot can move still, does not really have an effect to score with puzzle input but with test "vrvbvg" has impact
        elif len(list(filter(lambda x: x != 0, list(mapped_data.values())))) > 0:
            distance -= 1
    return distance


def solve(puzzle_data):
    """Solve the puzzle for the given input."""
    data = parse(puzzle_data)
    solution1 = part1(data)
    solution2 = part2(data)

    return solution1, solution2


def test():
    test1_data = parse("vvvvvv")
    solution1 = part1(test1_data)
    if solution1 == int(puzzle.examples[0].answer_a):
        print("TEST 1: YES!")
    else:
        print("was {} should have been {}".format(solution1, puzzle.examples[0].answer_a))

    test2_data = parse("roygbvroygbvroygbv")
    solution2 = part2(test2_data)
    if solution2 == int(puzzle.examples[0].answer_b):
        print("TEST 2: YES!")
    else:
        print("was {} should have been {}".format(solution2, puzzle.examples[0].answer_b))


if __name__ == "__main__":
    puzzle = Puzzle(year=2026, day=2)
    print(puzzle.examples)
    test()

    puzzle_input = puzzle.input_data
    solutions = solve(puzzle_input)
    print("\n".join(str(solution) for solution in solutions))