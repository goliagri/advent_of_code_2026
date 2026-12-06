#https://adventofcode.com/2026/day/5
import math 

INPUT_PATH = 'inputs/input_05.txt'

def execute_instruct(val : int, instruct : tuple[str, int, int] ) -> int:
    instruct_type, arg1, arg2 = instruct

    if instruct_type == 'bksp':
        return val // 10
    elif instruct_type == 'oct':
        i =  int(oct(val)[2:])
        return i
    elif instruct_type == 'replace':
        i =  int(str(val).replace(str(arg1), str(arg2)))
        return i
    elif instruct_type == 'append':
        i =  (val * 10**(math.ceil(math.log(arg1-.1, 10)))) + arg1
        return i
    elif instruct_type == 'mult':
        return val * arg1
    elif instruct_type == 'div':
        return val // arg1
    
def sum_all_possible_n_instruct_outcomes(instructions, n = 3):
    cur_vals = set([0])
    new_vals = set()
    for i in range(n):
        for val in cur_vals:
            for instruct in instructions:
                new_val = execute_instruct(val, instruct)
                new_vals.add(new_val)
        cur_vals = cur_vals.union(new_vals)
        new_vals = set()
    return sum(cur_vals)


def sum_all_reachables_under_n(instructions, n=10000):
    cur_vals = set([0])
    new_vals = set()
    while True:
        for val in cur_vals:
            for instruct in instructions:
                new_val = execute_instruct(val, instruct)
                if new_val >= n:
                    continue
                new_vals.add(new_val)
        
        temp = cur_vals.union(new_vals)
        if temp == cur_vals:
            return sum(cur_vals)
        cur_vals = temp
        new_vals = set()


def decode_instruct(instruct :str):
    #decodes string variant of instruction into (instruct_type, arg1, arg2)
    instruct = instruct[1:-1]
    if instruct == "bksp":
        return ('bksp', None, None)
    elif instruct == "oct":
        return ('oct', None, None)
    elif instruct[0] == "*":
        return ('mult', int(instruct[1:]), None)
    elif instruct[0] == "/":
        return ('div', int(instruct[1:]), None)
    elif "->" in instruct:
        arrow_loc = instruct.find('-')
        return ('replace', int(instruct[:arrow_loc]), int(instruct[arrow_loc+2:]))
    else:
        return ('append', int(instruct), None)
    

def parse_input(input_path):
    res = []
    with open(input_path, "r") as f:
        for line in f:
            instructs = line.rstrip("\n").split(' ')
            for instruct in instructs:
                res.append(decode_instruct(instruct))
    return res


def main():
    input = parse_input(INPUT_PATH)

    p1_sol = sum_all_possible_n_instruct_outcomes(input)
    p2_sol = sum_all_reachables_under_n(input)

    print(p1_sol)
    print(p2_sol)

    

if __name__ == "__main__":
    main() 