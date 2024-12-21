from aocd.models import Puzzle
import re

from y2024.d06.solution import Direction


def parse(data):
    return data.split("\n")


def get_route(current, destination, pad, direction_list):
    end_routes = []
    routes = [(current, [current], "")]
    while len(routes) > 0:
        route = routes.pop(0)
        current, history, route_string = route
        if current == destination:
            end_routes.append(route_string)
            continue

        directions = list(map(lambda x: ((current[0] + x[0], current[1] + x[1]), Direction(x)), direction_list))
        if pad == "dir":
            filtered = list(
                filter(lambda x: 0 <= x[0][0] <= 1 and 0 <= x[0][1] <= 2 and x[0] != (0, 0) and x[0] not in history,
                       directions))
        else:
            filtered = list(
                filter(lambda x: 0 <= x[0][0] <= 3 and 0 <= x[0][1] <= 2 and x[0] != (3, 0) and x[0] not in history,
                       directions))
        for f in filtered:
            (step, direction) = f
            if direction == Direction.RIGHT:
                c = ">"
            elif direction == Direction.LEFT:
                c = "<"
            elif direction == Direction.UP:
                c = "^"
            else:
                c = "v"
            routes.append((step, history + [step], route_string + c))
    min_route_len = min(list(map(lambda x: len(x), end_routes)))
    return list(filter(lambda x: len(x) == min_route_len, end_routes))


def route_on_dir_pad(sequences, dir_pad, direction_list):
    sequence_routes = []
    for sequence in sequences:
        current = dir_pad["A"]
        d_routes = []
        for c in sequence:
            destination = dir_pad[c]
            routes = get_route(current, destination, "dir", direction_list)
            if len(d_routes) == 0:
                for route in routes:
                    d_routes.append(route + "A")
            else:
                new_routes = []
                for route in routes:
                    for d_index in range(len(d_routes)):
                        new_route = d_routes[d_index] + route + "A"
                        new_routes.append(new_route)
                d_routes = new_routes
            current = destination

        sequence_routes.extend(d_routes)

    min_length = min(list(map(lambda x: len(x), sequence_routes)))
    return list(filter(lambda x: len(x) == min_length, sequence_routes))


def route_on_num_pad(sequences, num_pad, direction_list):
    sequence_routes = []
    for sequence in sequences:
        current = num_pad["A"]
        d_routes = []
        for c in sequence:
            if c != "A":
                destination = num_pad[int(c)]
            else:
                destination = num_pad["A"]
            routes = get_route(current, destination, "num", direction_list)
            if len(d_routes) == 0:
                for route in routes:
                    d_routes.append(route + "A")
            else:
                new_routes = []
                for route in routes:
                    for d_index in range(len(d_routes)):
                        new_route = d_routes[d_index] + route + "A"
                        new_routes.append(new_route)
                d_routes = new_routes
            current = destination
        sequence_routes.extend(d_routes)

    min_length = min(list(map(lambda x: len(x), sequence_routes)))
    return list(filter(lambda x: len(x) == min_length, sequence_routes))


def part1(data):
    """Solve part 1."""
    number_sum = 0
    direction_list = [e.value for e in Direction]
    num_pad = {7: (0, 0), 8: (0, 1), 9: (0, 2), 4: (1, 0), 5: (1, 1), 6: (1, 2), 1: (2, 0), 2: (2, 1), 3: (2, 2),
               0: (3, 1), 'A': (3, 2)}
    dir_pad = {"^": (0, 1), "A": (0, 2), "<": (1, 0), "v": (1, 1), ">": (1, 2)}
    numbers = {}
    moves = {}
    for d in data:
        numbers[d] = int(re.findall("\\d+", d)[0])
        d_routes = route_on_num_pad([d], num_pad, direction_list)

        dp1_routes = route_on_dir_pad(d_routes, dir_pad, direction_list)
        dp2_routes = route_on_dir_pad(dp1_routes, dir_pad, direction_list)
        moves[d] = len(dp2_routes[0])

    for d in data:
        number_sum += numbers[d] * moves[d]
    return number_sum


# brute force does not work
def part2(data):
    """Solve part 2."""
    number_sum = 0
    direction_list = [e.value for e in Direction]
    num_pad = {7: (0, 0), 8: (0, 1), 9: (0, 2), 4: (1, 0), 5: (1, 1), 6: (1, 2), 1: (2, 0), 2: (2, 1), 3: (2, 2),
               0: (3, 1), 'A': (3, 2)}
    dir_pad = {"^": (0, 1), "A": (0, 2), "<": (1, 0), "v": (1, 1), ">": (1, 2)}
    numbers = {}
    moves = {}
    for d in data:
        numbers[d] = int(re.findall("\\d+", d)[0])
        d_routes = route_on_num_pad([d], num_pad, direction_list)

        current_routes = d_routes
        for index in range(25):
            new_routes = route_on_dir_pad(current_routes, dir_pad, direction_list)
            current_routes = new_routes

        moves[d] = len(current_routes[0])

    for d in data:
        print("{}: {}*{}".format(d, numbers[d], moves[d]))
        number_sum += numbers[d] * moves[d]
    return number_sum


def solve(puzzle_data):
    """Solve the puzzle for the given input."""
    data = parse(puzzle_data)
    solution1 = part1(data)
    # solution2 = part2(data)

    return solution1, 0


def test():
    test1_data = parse("""029A
980A
179A
456A
379A""")
    solution1 = part1(test1_data)
    if solution1 == int(puzzle.examples[0].answer_a):
        print("TEST 1: YES!")
    else:
        print("was {} should have been {}".format(solution1, puzzle.examples[0].answer_a))

    test2_data = parse("""029A
980A
179A
456A
379A""")
    # solution2 = part2(test2_data)
    # if solution2 == int(31):
    #    print("TEST 2: YES!")
    # else:
    #     print("was {} should have been {}".format(solution2, 31))


if __name__ == "__main__":
    puzzle = Puzzle(year=2024, day=21)
    print(puzzle.examples)
    test()

    puzzle_input = puzzle.input_data
    solutions = solve(puzzle_input)
    print("\n".join(str(solution) for solution in solutions))
