from aocd.models import Puzzle



def parse(data):
    rows = data.split()
    trees = []
    for row in range(len(rows)):
        for col in range(len(rows[row])):
            if rows[row][col] == "#":
                trees.append((row, col))

    return trees


def part1(data):
    """Solve part 1."""
    squares = 0
    while data:
        tree = data.pop(0)
        for treeInSameRow in list(filter(lambda x: x[0] == tree[0], data)):
            if (len(list(filter(lambda x: x == (tree[0] + treeInSameRow[1] - tree[1],tree[1]), data))) > 0 and
                    len(list(filter(lambda x: x == (tree[0] + treeInSameRow[1] - tree[1],treeInSameRow[1]), data))) > 0):
                squares += 1


    return squares

def part2(data):
    """Solve part 2."""
    squares = 0
    while data:
        tree = data.pop(0)
        # WAAAY too slow, but gets the answer
        #print(tree)
        for remainingTree in data:
            relative = (tree[0]- remainingTree[0] , tree[1] - remainingTree[1])
            if (len(list(filter(lambda x: x == (tree[0] + relative[1], tree[1] - relative[0]), data))) > 0 and
                    len(list(filter(lambda x: x == (tree[0] + relative[1] - relative[0], tree[1] - relative[0] - relative[1]), data))) > 0):
                squares += 1

    return squares


def solve(puzzle_data):
    """Solve the puzzle for the given input."""
    data = parse(puzzle_data)
    solution1 = part1(data)
    data2 = parse(puzzle_data)
    solution2 = part2(data2)

    return solution1, solution2


def test():
    test1_data = parse("#.#.#\n.....\n#.#.#\n.....\n#.#.#")#puzzle.examples[0].input_data)
    solution1 = part1(test1_data)
    if solution1 == int(5):
        print("TEST 1: YES!")
    else:
        print("was {} should have been {}".format(solution1, puzzle.examples[0].answer_a))

    test2_data = parse("""
    ..#....
    ....#..
    .#....#
    ...#...
    #....#.
    ..#....
    ....#..
    """)#puzzle.examples[0].input_data)
    solution2 = part2(test2_data)
    if solution2 == int(6):
        print("TEST 2: YES!")
    else:
        print("was {} should have been {}".format(solution2, puzzle.examples[0].answer_b))


if __name__ == "__main__":
    puzzle = Puzzle(year=2026, day=3)
    print(puzzle.examples)
    test()
    # 3210 too high

    puzzle_input = puzzle.input_data
    solutions = solve(puzzle_input)
    print("\n".join(str(solution) for solution in solutions))