#https://adventofcode.com/2026/day/6
import math 
import copy
import random
import numpy as np

INPUT_PATH = 'inputs/input_06.txt'

def drop_from_grid(graph, node):
    if node in graph:
        graph.pop(node)
    for other_node in graph:
        graph[other_node] -= set([node])
    return graph

def cut_adjacencies(graph, node):
    for other_node in graph:
        graph[other_node] -= set([node])
    return graph

def get_grid_center(grid : dict):
    reduced_grid = copy.deepcopy(grid)
    while len(reduced_grid) > 1:
        boundary_nodes = [node for node in reduced_grid if len(reduced_grid[node]) < 4]

        for boundary_node in boundary_nodes:
            reduced_grid = drop_from_grid(reduced_grid, boundary_node)
        '''
        for boundary_node in boundary_nodes:
            reduced_grid.pop(boundary_node)
        for node in reduced_grid:
            reduced_grid[node] -= set(boundary_nodes)
        '''   

    return list(reduced_grid)[0]

def orient_grid(grid_graph : dict, positions : list[tuple[int, tuple[int, int]]], target_val: int):
    center = get_grid_center(grid_graph)
    dim = int(len(grid_graph)**(1/2))
    pos_grid = [[-1 for _ in range(dim)] for _ in range(dim)]

    grid_center = dim // 2
    #first we choose an arbitary orientation for the inner 3x3
    pos_grid[grid_center][grid_center] = center
    
    reduced_grid = copy.deepcopy(grid_graph)
    reduced_grid = drop_from_grid(reduced_grid, center)

    center_adjs = list(grid_graph[center])
    while True:
        try:
            pos_grid[grid_center-1][grid_center] = center_adjs[0]
            pos_grid[grid_center+1][grid_center] = center_adjs[1]
            pos_grid[grid_center][grid_center-1] = center_adjs[2]
            pos_grid[grid_center][grid_center+1] = center_adjs[3]

            pos_grid[grid_center-1][grid_center-1] = list(reduced_grid[pos_grid[grid_center-1][grid_center]].intersection(reduced_grid[pos_grid[grid_center][grid_center-1]]))[0]
            pos_grid[grid_center+1][grid_center-1] = list(reduced_grid[pos_grid[grid_center+1][grid_center]].intersection(reduced_grid[pos_grid[grid_center][grid_center-1]]))[0]
            pos_grid[grid_center-1][grid_center+1] = list(reduced_grid[pos_grid[grid_center-1][grid_center]].intersection(reduced_grid[pos_grid[grid_center][grid_center+1]]))[0]
            pos_grid[grid_center+1][grid_center+1] = list(reduced_grid[pos_grid[grid_center+1][grid_center]].intersection(reduced_grid[pos_grid[grid_center][grid_center+1]]))[0]
            break
        except IndexError:
            random.shuffle(center_adjs)

    def get_single_adjacency_from_center(x,y):
        return list(reduced_grid[pos_grid[grid_center + x][grid_center + y]])[0]
    in_grid = [item for sublist in pos_grid for item in sublist]
    #repeatedly do the above (now only one possible orientation for everything else)
    for i in range(2,grid_center+1):
        #print(np.matrix(pos_grid)[grid_center-i:grid_center+i+1,grid_center-i:grid_center+i+1])
        for node in in_grid:
            reduced_grid = cut_adjacencies(reduced_grid, node)
        for j in range(i+1):
            print(np.matrix(pos_grid)[grid_center-i:grid_center+i+1,grid_center-i:grid_center+i+1])
            pos_grid[grid_center-i][grid_center-j] = get_single_adjacency_from_center(-i+1,-j)
            pos_grid[grid_center+i][grid_center-j] = get_single_adjacency_from_center(i-1,-j)
            pos_grid[grid_center-j][grid_center-i] = get_single_adjacency_from_center(-j,-i+1)
            pos_grid[grid_center-j][grid_center+i] = get_single_adjacency_from_center(-j,i-1)
            if j > 0 and j < i:
                pos_grid[grid_center-i][grid_center+j] = get_single_adjacency_from_center(-i+1, j)
                pos_grid[grid_center+i][grid_center+j] = get_single_adjacency_from_center(i-1, j)
                pos_grid[grid_center+j][grid_center-i] = get_single_adjacency_from_center(j,-i+1)
                pos_grid[grid_center+j][grid_center+i] = get_single_adjacency_from_center(j,i-1)   


    
    def orientation_correct(grid, coord_offset):
        for val, coords in positions:
            if coords[0] - coord_offset[0] >= grid.shape[0] or coords[1] - coord_offset[1] >= grid.shape[1] or coords[0] - coord_offset[0] < 0 or coords[1] - coord_offset[1] < 0:
                return False
            if grid[coords[0] - coord_offset[0], coords[1] - coord_offset[1]] != val:
                return False
        return True
    
    with np.printoptions(threshold=np.inf):
        print(pos_grid)

    pos_grid = np.matrix(pos_grid)
    for k in range(-50,50):
        for l in range(-30,30):
            coord_offset = (k,l)
            for i in range(2):
                if i==1:
                    pos_grid = np.flip(pos_grid)
                for j in range(4):
                    if orientation_correct(pos_grid, coord_offset):
                        loc = np.argwhere(pos_grid == target_val)[0]
                        return (int(loc[0]) + coord_offset[0], int(loc[1]) + coord_offset[1])
                    pos_grid = np.rot90(pos_grid)

    print('not found')




def parse_input(input_path):
    res = {}
    with open(input_path, "r") as f:
        for line in f:
            line = line.rstrip("\n")
            node, adj = line.split('-')
            adj = set([int(x) for x in adj.split(',')])
            node = int(node)
            res[node] = adj

    cur_keys = list(res.keys())
    for node in cur_keys:
        for adj_node in res[node]:
            if not adj_node in res:
                res[adj_node] = set()
            res[adj_node].add(node)

    return res


def main():
    input = parse_input(INPUT_PATH)

    p1_sol = get_grid_center(input)
    p2_sol = orient_grid(input, [(1,(47,30)), (2,(29,59)), (3,(56,35))], 2026)
    #p2_sol = orient_grid(input, [(5,(25,25)), (7,(25,24))], 8)

    print(p1_sol)
    print(p2_sol)

    

if __name__ == "__main__":
    main() 