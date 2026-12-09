#https://adventofcode.com/2026/day/9
import math 
import copy

INPUT_PATH = 'inputs/input_09.txt'

PIECE_PRINT_TIME_DICT = {
    '|':2,
    '-':3,
    'F':5,
    '7':7,
    'L':11,
    'J':13,
    '#':0,
    '.':0
}

# 1 up, 2 right, 3 down, 4 left
PIECE_DIRECTION_DICT : dict[str, frozenset[int]] = { 
    '#':frozenset([]),
    '|':frozenset([1,3]),
    '-':frozenset([2,4]),
    'F':frozenset([2,3]),
    '7':frozenset([3,4]),
    'L':frozenset([1,2]),
    'J':frozenset([1,4]),
    '.':frozenset([])
}

DIRECTION_PIECE_DICT : dict[frozenset[int], str] = {PIECE_DIRECTION_DICT[k]: k for k in PIECE_DIRECTION_DICT.keys()}

def fill_derivable_grid(grid : list[list[str]]):
    #everywhere '.' decide if we can have a connection in each of 4 directions, for places where there is exactly 2 can fill in
    cur_grid = copy.deepcopy(grid)
    made_change = True
    while made_change:
        made_change = False
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if cur_grid[i][j] == '.':
                    '''
                    print('--------------------------')
                    print(i,j)
                    x_low = max(0, i-1)
                    x_high = min(i+1, len(grid)-1)
                    y_low = max(0, j-1)
                    y_high = min(j+1 , len(grid[0])-1)
                    for q in range(x_low, x_high+1):
                        print(cur_grid[q][y_low:y_high+1])
                    '''
                    forced_directions = set()
                    wildcard_directions = set()
                    for  k, (x,y) in enumerate([(i+1, j), (i,j-1), (i-1,j), (i,j+1)]): #k tracks direction of (x,y) -> (i,j) in the same representation as PIECE_DIRECTION_DICT
                        k = k+1
                        if x < 0 or y < 0 or x >= len(cur_grid) or y >= len(cur_grid[0]):
                            continue
                        if k in PIECE_DIRECTION_DICT[cur_grid[x][y]]:
                            forced_directions.add(((k+1) % 4)+1 )
                        if cur_grid[x][y] == '.':
                            wildcard_directions.add(((k+1) % 4)+1 )
                    if len(forced_directions) == 2:
                        forced_directions = frozenset(forced_directions)
                        cur_grid[i][j] = DIRECTION_PIECE_DICT[forced_directions]
                        made_change = True
                        continue
                    valid_directions = forced_directions.union(wildcard_directions)
                    if len(valid_directions) == 2:
                        valid_directions = frozenset(valid_directions)
                        cur_grid[i][j] = DIRECTION_PIECE_DICT[valid_directions]
                        made_change = True
    return cur_grid

def get_print_time(grid : list[list[str]]):
    res = 0
    for i in range(len(grid)):
        for j in range(len(grid[0])):
            piece_time_mult = PIECE_PRINT_TIME_DICT[grid[i][j]]
            res += piece_time_mult * (1 + i + (1000*j))
    return res


def fill_and_get_print_time(grid : list[list[str]]):
    derivable_grid = fill_derivable_grid(grid)
    print(grid)
    print('!!!')
    print(derivable_grid)
    return get_print_time(derivable_grid)

def parse_input(input_path):
    res = []
    with open(input_path, "r") as f:
        for line in f:
            res.append(list(line.rstrip('\n')))
    return res


def main():
    input = parse_input(INPUT_PATH)

    p1_sol = fill_and_get_print_time(input)
    p2_sol = None

    print(p1_sol)
    print(p2_sol)

    

if __name__ == "__main__":
    main() 