#https://adventofcode.com/2026/day/3
import math 
import itertools

INPUT_PATH = 'inputs/input_03.txt'

TREE_CHAR = '#'

def count_rectangles(grid):
    '''
    Define f_n = {(a,b) in N x N s.t. grid[a][n] = #, grid[b][n] = #, a > b}
    and q = {(a,b,c,d) in N x N s.t. (a,b) in f_c and (a,b) in f_d}
    The set of rectangles with trees as enpoints is one-to-one with q, as every square is defined by two rows which each have trees in the same two columns. 
    And this is faster than just iterating over all possible rectangles.
    '''
    row_tree_idxs = []
    for i in range(len(grid)):
        row_tree_idxs.append(set([j for j, x in enumerate(grid[i]) if x == TREE_CHAR]))

    res = 0
    for i in range(len(grid)):
        for j in range(i+1, len(grid)):
            shared_tree_pos_count = row_tree_idxs[i].intersection(row_tree_idxs[j])
            res += math.comb(shared_tree_pos_count, 2)

    return res

def count_squares(grid):
    
    row_tree_idxs = []
    for i in range(len(grid)):
        row_tree_idxs.append(set([j for j, x in enumerate(grid[i]) if x == TREE_CHAR]))

    res = 0
    for i in range(len(grid)):
        for j in range(i+1, len(grid)):
            shared_tree_pos = sorted(list(row_tree_idxs[i].intersection(row_tree_idxs[j])), reverse=True)
            for k in range(len(shared_tree_pos)):
                for l in range(k+1, len(shared_tree_pos)):
                    if shared_tree_pos[k] - shared_tree_pos[l] == j - i:
                        res += 1
    return res


def count_rotated_squares(grid):
    # enumerate over ever pair of trees, then check if the corresponding pair located bellow exist
    tree_coords = [(i,j) for i,j in itertools.product(range(len(grid)), range(len(grid[0]))) if grid[i][j] == TREE_CHAR]

    def square_exists(top_left, top_right):
        offset = (top_right[0] - top_left[0], top_right[1] - top_left[1])
        bot_left = (top_left[0] + offset[1], top_left[1] - offset[0])
        bot_right = (top_right[0] + offset[1]  , top_right[1] - offset[0])
        if bot_left[0] < 0 or bot_left[0] >= len(grid) or bot_right[0] < 0 or bot_right[0] >= len(grid) or bot_left[1] < 0 or bot_left[1] >= len(grid[0]) or bot_right[1] < 0 or bot_right[1] >= len(grid[0]):
            return False
        return grid[bot_left[0]][bot_left[1]] == TREE_CHAR and grid[bot_right[0]][bot_right[1]] == TREE_CHAR

    res = 0
    for top_left, top_right in itertools.product(tree_coords, tree_coords):
        #need to choose a cannonical "top left" to not double count
        if top_left[0] > top_right[0] and top_left[1] <= top_right[1]:
            if square_exists(top_left, top_right):
                res += 1
    return res

def parse_input(input_path):
    with open(input_path, "r") as f:
        res = [list(line.rstrip("\n")) for line in f]
    return res


def main():
    input = parse_input(INPUT_PATH)
    p1_sol = count_squares(input)
    p2_sol = count_rotated_squares(input)

    print(p1_sol)
    print(p2_sol)


if __name__ == "__main__":
    main() 