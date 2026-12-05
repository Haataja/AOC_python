import math

import itertools
from aocd.models import Puzzle



def parse(data):
    return data.split()

def oct(integer):
    d = math.floor(integer / 8)
    reminder = integer % 8
    oct_val = "" + str(reminder)
    while d != 0:
        reminder = d % 8
        d = math.floor(d / 8)
        oct_val = str(reminder) + oct_val
    
    return int(oct_val)

def calculate_number(data):
    number = "0"
    for button in data:
        if "*" in button:
            number = str(int(number) * int(list(filter(str.isdigit, button))[0]))
        elif "/" in button:
            number = str(math.floor(int(number) / int(list(filter(str.isdigit, button))[0])))
        elif "->" in button:
            number = number.replace(list(filter(str.isdigit, button))[0], list(filter(str.isdigit, button))[1]) 
        elif button == "[oct]":
            number = str(oct(int(number)))
        elif button == "[bksp]":
            if len(number) > 1:
                number = number[0:len(number) -1]
            else:
                number = "0"
        else:
            if number == "0": 
                number = button[1] 
            else: 
                number = number + button[1]
    return number
            
def part1(data):
    """Solve part 1."""
    combinations = list(itertools.product(data, repeat = 3))
    # print(permutations)
    numbers = set([])
    for permutation in combinations:
        number = calculate_number(permutation)
        numbers.add(int(number))
    
    return sum(list(numbers))

def calculate_next_number(button, value):
    
    if "*" in button:
        number = str(int(value) * int(list(filter(str.isdigit, button))[0]))
    elif "/" in button:
        number = str(math.floor(int(value) / int(list(filter(str.isdigit, button))[0])))
    elif "->" in button:
        number = str(value).replace(list(filter(str.isdigit, button))[0], list(filter(str.isdigit, button))[1])
    elif button == "[oct]":
        number = str(oct(value))
    elif button == "[bksp]":
        if len(str(value)) > 1:
            number = str(value)[0:len(str(value)) -1]
        else:
            number = "0"
    else:
        if value == "0":
            number = button[1]
        else:
            number = str(value) + button[1]
            
    if len(number) > 4:
        return value
    else:
        return int(number)

def part2(data):
    """Solve part 2."""
    lists = list(map(lambda x: (x, 0), data))
    #print(lists)
    numbers = []
    i = 0
    while len(lists) > 0 and i < 500000: # Took 465489 rounds to get to the solution 
        print(len(lists), len(numbers)) ## Want to see the number of permutations first go up and then come down
        current_button, value = lists.pop(0)
        #print(current_button, value)
        current_value = calculate_next_number(current_button, value)
        if current_value != value:
            if (current_button, current_value) not in numbers:
                numbers.append((current_button, current_value))
                for button in data:
                    lists.append((button, current_value))
            
        i += 1

    print("took ",i, " rounds")
    return sum(set(map(lambda x: x[1], numbers)))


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

    test2_data = parse(puzzle.examples[0].input_data)
    solution2 = part2(test2_data)
    if solution2 == int(puzzle.examples[0].answer_b):
        print("TEST 2: YES!")
    else:
        print("was {} should have been {}".format(solution2, puzzle.examples[0].answer_b))


if __name__ == "__main__":
    puzzle = Puzzle(year=2026, day=5)
    print(puzzle.examples)
    test()

    puzzle_input = puzzle.input_data
    solutions = solve(puzzle_input)
    print("\n".join(str(solution) for solution in solutions))