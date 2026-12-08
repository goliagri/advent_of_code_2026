#https://adventofcode.com/2026/day/8
import math 

INPUT_PATH = 'inputs/input_08.txt'

def get_password_brute(password_generator : tuple[str, int, int]):
    seed, start_idx, length = password_generator
    necesary_len = start_idx + length 

    def gen_pass_series(init, terminal_len):
        cur = init
        i = 0
        while len(cur) < terminal_len:
            cur += cur[i:i*2+1][::-1]
            i+=1 
        return cur

    series = gen_pass_series(seed, necesary_len)
    return series[start_idx-1:start_idx+length-1]

def get_password_efficient(password_generator : tuple[str, int, int]):
    #abc -> abca -> abcabc -> abcabccab
    # k is covered by tth append where t(t+1)/2 = k - n
    # t^2 + t + 2n - 2k = 0
    # t = floor(-1 _\- sqrt(1 + 8(k-n))/2)
    seed, start_idx, length = password_generator

    def get_char_recursive(seed : str, pos : int):
        #NOTE pos is 1-indexed
        n = len(seed)
        if pos <= n:
            return seed[pos-1]
        iteration_num = math.ceil((-1 + math.sqrt(1+8*(pos-n)))/2) #quadratic eqn application derived in header
        iteration_end = n + iteration_num*(iteration_num+1)//2
        offset = iteration_end - pos 
        if iteration_num + offset >= pos:
            raise Exception('recursion not converging')
        return get_char_recursive(seed, iteration_num + offset)

    res = ''
    for i in range(start_idx, start_idx+length):
        res += get_char_recursive(seed, i)
    return res


def parse_input(input_path):
    res = [0, '', 0]
    with open(input_path, "r") as f:
        for line in f:
            line = line.rstrip('\n').split(':')
            if line[0] == "Seed":
                res[0] = line[1][1:]
            elif line[0] == "Password start":
                res[1] = int(line[1][1:])
            elif line[0] == "Password length":
                res[2] = int(line[1][1:])
    return tuple(res)


def main():
    input = parse_input(INPUT_PATH)

    p1_sol = get_password_brute(input)
    seed, start_idx, length = input
    input = (seed, start_idx + 100000000000000, length)
    p2_sol = get_password_efficient(input)

    print(p1_sol)
    print(p2_sol)

    

if __name__ == "__main__":
    main() 