#https://adventofcode.com/2026/day/4
import math 

INPUT_PATH = 'inputs/input_04.txt'

WILDCARD_CHAR = '?'

def get_min_instruction(barcode):
    # for every given possible length of instructions n, it is valid if every set of indices modulo n+1 setminus ? <= 1.

    def instruction_len_is_valid(n):
        for j in range(0,n):

            #j_offset_idxs = [x for x in range(0, len(barcodes), j)]
            j_offset_charset = set(barcode[j::n]) - set(WILDCARD_CHAR)
            if len(j_offset_charset) > 1:
                return False
        return True


    for i in range(1, len(barcode)):
        if instruction_len_is_valid(i):
            return i
    return len(barcode)

def get_min_instructions(barcode):
    return sum([get_min_instruction(line) for line in barcode])


def parse_input(input_path):
    res = []
    with open(input_path, "r") as f:
        for line in f:
            res.append(list(line.rstrip("\n")))
    return res


def main():
    input = parse_input(INPUT_PATH)

    p1_sol = get_min_instructions(input)
    p2_sol = get_min_instruction([char for line in input for char in line])

    print(p1_sol)
    print(p2_sol)

    

if __name__ == "__main__":
    main() 