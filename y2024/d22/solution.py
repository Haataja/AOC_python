from aocd.models import Puzzle


def parse(data):
    return list(map(lambda x: int(x), data.split()))


def part1(data):
    """Solve part 1."""
    number_sum = 0
    for number in data:
        secret_number = number
        for time in range(2000):
            step_1 = ((secret_number * 64) ^ secret_number) % 16777216
            step_2 = ((int(step_1 / 32)) ^ step_1) % 16777216
            secret_number = ((step_2 * 2048) ^ step_2) % 16777216

        number_sum += secret_number
    return number_sum


def get_banana(sequence, store):
    for index in range(len(store) - 3):
        if store[index][1] == sequence[0] and store[index + 1][1] == sequence[1] and store[index + 2][1] == sequence[
                2] and store[index + 3][1] == sequence[3]:
            return store[index + 3][0]

    return 0

# this is sloooooooow!
def part2(data):
    """Solve part 2."""
    number_sum = 0
    changes = []
    for number in data:
        digit_to_change = []
        secret_number = number
        previous_bananas = int(str(secret_number)[-1])
        for time in range(2000):
            step_1 = ((secret_number * 64) ^ secret_number) % 16777216
            step_2 = ((int(step_1 / 32)) ^ step_1) % 16777216
            secret_number = ((step_2 * 2048) ^ step_2) % 16777216

            digit_to_change.append((int(str(secret_number)[-1]), int(str(secret_number)[-1]) - previous_bananas))
            previous_bananas = int(str(secret_number)[-1])
        changes.append(digit_to_change)

    max_bananas = []
    known = {}
    for store_index in range(len(changes)):
        bananas = []
        c = changes.copy()
        first = c.pop(store_index)
        for index in range(len(first) - 3):
            cost = first[index + 3][0]
            sequence = list(map(lambda x: x[1], first[index:index + 4]))
            # print("cost {} index {}, seq {}".format(cost, index, sequence))
            for store in range(len(c)):
                if store >= store_index:
                    change_index = store + 1
                else:
                    change_index = store
                if (change_index, str(sequence)) in known:
                    cost += known[(change_index, str(sequence))]
                else:
                    o = get_banana(sequence, c[store])
                    cost += o
                    known[(change_index, str(sequence))] = o
            bananas.append(cost)
        max_bananas.append(max(bananas))
        if store_index == 0:
            print(known)
        print(max_bananas)
    return max(max_bananas)


def solve(puzzle_data):
    """Solve the puzzle for the given input."""
    data = parse(puzzle_data)
    solution1 = part1(data)
    solution2 = part2(data)

    return solution1, solution2


def test():
    test1_data = parse("""1
10
100
2024""")
    solution1 = part1(test1_data)
    if solution1 == int(puzzle.examples[0].answer_a):
        print("TEST 1: YES!")
    else:
        print("was {} should have been {}".format(solution1, puzzle.examples[0].answer_a))

    test2_data = parse("""1
2
3
2024""")
    solution2 = part2(test2_data)
    if solution2 == int(23):
        print("TEST 2: YES!")
    else:
        print("was {} should have been {}".format(solution2, 31))


if __name__ == "__main__":
    puzzle = Puzzle(year=2024, day=22)
    print(puzzle.examples)
    test()

    puzzle_input = puzzle.input_data

    solutions = solve(puzzle_input)
    print("\n".join(str(solution) for solution in solutions))
