#https://adventofcode.com/2026/day/2
import math 

INPUT_PATH = 'inputs/input_02.txt'

def get_travel_distance(program, pattern=['r','o','y','g','b','v']):
    res = 0
    pattern_pos = 0
    pattern_len = len(pattern)

    for order in program:
        if not order in pattern:
            raise Exception('unknown location {}'.format(order))
        
        new_pattern_pos = pattern.index(order)
        change = (new_pattern_pos - pattern_pos) % pattern_len
        if change == 0:
            change = pattern_len
        res += change
        pattern_pos = new_pattern_pos
        
    return res

def make_longest_travel_program(program, pattern=['r','o','y','g','b','v']):
    optimal_dest_order = list(pattern[0]) + pattern[1:][::-1]
    print(optimal_dest_order)
    res = sorted(program, key=lambda x: optimal_dest_order.index(x))
    return res

def parse_input(input_path):
    res = []
    with open(input_path, "r") as f:
        res = list(f.readline().strip())
    return res


def main():
    input = parse_input(INPUT_PATH)

    p1_sol = get_travel_distance(input)

    longest_program = make_longest_travel_program(input)
    p2_sol = get_travel_distance(longest_program)

    print(p1_sol)
    print(p2_sol)

    

if __name__ == "__main__":
    main() 