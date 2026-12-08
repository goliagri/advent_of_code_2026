#https://adventofcode.com/2026/day/7
import math 

INPUT_PATH = 'inputs/input_07.txt'

def get_prereq_map(information):
    res = {}
    for clue in information:
        code, inf_type, arg1, arg2, arg3 = clue
        if inf_type == 'location':
            res[clue] = (set())
        elif inf_type == 'midpoint':
            res[clue] = (set([arg1, arg2]))
        elif inf_type == 'displacement':
            res[clue] = (set([arg1]))
        elif inf_type == 'extrapolate':
            res[clue] = (set([arg1,arg2]))
        else:
            raise Exception('unknown type {}'.format(inf_type))
    return res


def find_location(information, final_loc = 'SHOVEL'):
    prereq_map = get_prereq_map(information)
    locations = {}

    def get_solvable_clues(solved_locs):
        res = []
        for clue in information:
            if not clue[0] in solved_locs and not prereq_map[clue] - solved_locs:
                res.append(clue)
        return res

    prev_solved_locs = -1
    while len(locations) < len(information):
        solved_locs = set(locations.keys())
        if prev_solved_locs != -1 and prev_solved_locs == solved_locs:
            raise Exception('no solution found, {} locations found {}'.format(len(solved_locs),solved_locs))
        if final_loc in solved_locs:
            return locations[final_loc]
        solvable = get_solvable_clues(solved_locs)
        for clue in solvable:
            code, inf_type, arg1, arg2, arg3 = clue

            if inf_type == 'location':
                locations[code] = (arg1,arg2)
            elif inf_type == 'midpoint':
                point1 = locations[arg1]
                point2 = locations[arg2]
                locations[code] = ((point1[0] + point2[0])/2, (point1[1] + point2[1])/2)
            elif inf_type == 'displacement':
                point = locations[arg1]
                locations[code] = [point[0] + arg2, point[1] + arg3]
            elif inf_type == 'extrapolate':
                point1 = locations[arg1]
                point2 = locations[arg2]
                locations[code] = (2 * point2[0] - point1[0], 2* point2[1] - point1[1])
            else:
                raise Exception('unknown type {}'.format(inf_type))

        prev_solved_locs = solved_locs 
        
        

    if not final_loc in locations:
        raise Exception('Final location {} not found'.format(final_loc))
    return locations[final_loc]
                    
def augment_information(information):
    #need to handel special cases of reasoning from combinations of information including:
    #  fixed point <-> midpoint <-> midpoint <-> .... <-> fixed point
    #  fixed_point <-> midpoint <-> midpoint <-> .... displaced point from EITHER afformentioned fixed_point or midpoints

    #ok steps, (1) identify midpoint chains, (2) displacement from midpoint pointing to displacemnt, (3) displacement from midpoint part of midpoint chain ... is this actually a seperate case??? 
    
    pass

def parse_input(input_path):
    res = []
    with open(input_path, "r") as f:
        for line in f:
            line = line.rstrip('\n').split(' ')
            code = line[0]
            if line[2] == 'at':
                type = 'location'
                arg_1, arg_2 = [int(x) for x in line[3].split(',')]
                arg_3 = None
            elif line[2] == 'between':
                type = 'midpoint'
                arg_1 = line[3]
                arg_2 = line[5]
                arg_3 = None

                #also can extrapolate
                res.append((arg_1, 'extrapolate', arg_2, code, None))
                res.append((arg_2, 'extrapolate', arg_1, code, None))
            else:
                type = 'displacement'
                arg_1 = line[4]
                arg_2, arg_3 = [int(x) for x in line[2].split(',')]

                #also can reason backwards 
                res.append((arg_1, type, code, -arg_2, -arg_3))

            res.append((code, type, arg_1, arg_2, arg_3))
    return res


def main():
    input = parse_input(INPUT_PATH)

    p1_sol = find_location(input, 'SHOVEL')
    p2_sol = find_location(input, 'X')

    print(p1_sol)
    print(p2_sol)

    

if __name__ == "__main__":
    main() 