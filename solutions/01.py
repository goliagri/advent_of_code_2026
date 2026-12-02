#https://adventofcode.com/2026/day/1
import math 

INPUT_PATH = 'inputs/input_01.txt'

def find_common_n_vals(lst, order, n):
    '''
    given a list input, return a list containing the n most repeated elements of the list
    '''
    counter = {}
    for x in lst:
        if not x in counter:
            counter[x] = 0
        counter[x] += 1
    if order == "most":
        res = sorted(counter.keys(), reverse=True, key = lambda p: counter[p])[:n]
    elif order == "least":
        res = sorted(counter.keys(), key = lambda p: counter[p])[:n]
    else:
        raise Exception('invalid order value: {}. Must be either most or least'.format(order))
    return res

def mult_common_n_vals(lst, order, n):
    if order == "most":
        vals = find_common_n_vals(lst, order, n)
    elif order == "least":
        vals = find_common_n_vals(lst, order, n)
    else:
        raise Exception('invalid order value: {}. Must be either most or least'.format(order))
    res = math.prod(vals)
    return res
    

 
def parse_input(input_path):
    #parses text document of one integer per line into a list of integers.
    res = []
    with open(input_path, "r") as f:
        for line in f:
            res.append(int(line.rstrip("\n")))
    return res


def main():
    input = parse_input(INPUT_PATH)

    p1_sol = mult_common_n_vals(input, "most", 3)
    p2_sol = mult_common_n_vals(input, "least", 3)

    print(p1_sol)
    print(p2_sol)

    

if __name__ == "__main__":
    main() 