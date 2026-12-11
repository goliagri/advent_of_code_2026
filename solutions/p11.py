#https://adventofcode.com/2026/day/11
from __future__ import annotations
import math 
import bisect

INPUT_PATH = 'inputs/input_11.txt'


def run_inverted_accumulator_brute(instructs, seed): #too slow
    # instruct = (opp_type, arg, cond_type, cond)
    frontier = set([seed])
    for i, instruct in enumerate(instructs[::-1]):
        print(i)
        new_frontier = set()
        for val in frontier:
            #dont pass if statement
            if not instruct[2] is None:
                if instruct[2] == '>' and val <= instruct[3]:
                    new_frontier.add(val)
                elif instruct[2] == '<' and val >= instruct[3]:
                    new_frontier.add(val)

            #do pass if statement
            if instruct[0] == '+':
                prev_val = val - instruct[1]
            elif instruct[0] == '-':
                # new = arg - prev --> prev = arg - new
                prev_val = instruct[1] - val          
            else:
                raise Exception('invalid opperation type {}'.format(instruct[0]))
            if not instruct[2] is None:
                if instruct[2] == '>' and prev_val <= instruct[3]:
                    continue
                elif instruct[2] == '<' and prev_val >= instruct[3]:
                    continue  
            new_frontier.add(prev_val)
        frontier = new_frontier

    return len(frontier)

#range set helpers
class Range:
    # defines range [min, max] inclusive
    def __init__(self, min_val, max_val):
        self.min = min_val
        self.max = max_val 

    def intersect(self, range2 : "Range"):
        new_min = max(self.min, range2.min)
        new_max = min(self.max, range2.max)
        if new_max >= new_min:
            return Range(new_min, new_max)
        return Range(0,-1)

class RangeList:

    def __init__(self):
        self.ranges = []

    def add(self, new : Range):
        if new.min > new.max:
            return
        lo, hi = new.min, new.max
        range_start_idx = bisect.bisect_left(self.ranges, lo, key=lambda x : x.min) 

        if range_start_idx > 0 and self.ranges[range_start_idx-1].max >= lo-1:
            range_start_idx -= 1
            lo = self.ranges[range_start_idx].min
            
        range_end_idx = range_start_idx
        while range_end_idx<len(self.ranges) and self.ranges[range_end_idx].min <= hi +1:
            hi = max(hi, self.ranges[range_end_idx].max)
            range_end_idx+=1

        self.ranges[range_start_idx:range_end_idx] = [Range(lo, hi)]

    def size(self) -> int: 
        return sum(r.max - r.min + 1 for r in self.ranges)

    def __iter__(self):
        for range_obj in self.ranges:
            yield range_obj

    def __str__(self) -> str :
        res = '['
        for range_val in self.ranges:
            res += ('({} , {})'.format(range_val.min, range_val.max))
        res += ']'
        return res
        

def run_inverted_accumulator_fast(instructs, seed):
    #have to deal with ranges instead of values

    frontier = RangeList()
    new_range = Range(seed,seed)
    frontier.add(new_range)
    for instruct in instructs[::-1]:
        new_frontier = RangeList()

        identity_range = Range(0,-1)
        if not instruct[2] is None:
            if instruct[2] == '>':
                identity_range = Range(-math.inf, instruct[3])
            elif instruct[2] == '<':
                identity_range = Range(instruct[3], math.inf)
        
        for cur_range in frontier:
            new_frontier.add(identity_range.intersect(cur_range))

            if instruct[0] == '+':
                maps_to_range = Range(cur_range.min-instruct[1], cur_range.max - instruct[1])
            elif instruct[0] == '-':
                maps_to_range = Range(instruct[1] - cur_range.max, instruct[1] - cur_range.min)
            else:
                raise Exception('unknown instruct {}'.format(instruct[0]))

            if instruct[2] == '>':
                pass_if_statement_range = Range(instruct[3]+1, math.inf)
            elif instruct[2] == '<':
                pass_if_statement_range = Range(-math.inf, instruct[3] - 1)
            else:
                pass_if_statement_range =Range(-math.inf, math.inf)
            new_frontier.add(maps_to_range.intersect(pass_if_statement_range))

        frontier = new_frontier
    
    return frontier.size()


def run_accumulator(instructs, seed):
    res = seed

    for instruct in instructs:
        # instruct = (opp_type, arg, cond_type, cond)
        if not instruct[2] is None:
            if instruct[2] == '>' and res <= instruct[3]:
                continue
            elif instruct[2] == '<' and res >= instruct[3]:
                continue
        if instruct[0] == '+':
            res += instruct[1]
        elif instruct[0] == '-':
            res = instruct[1] - res
        else:
            raise Exception('invalid opperation type {}'.format(instruct[0]))
    return res


def parse_input(input_path):
    res = []
    with open(input_path, "r") as f:
        for line in f:
            line = line.rstrip('\n')[6:]
            if '>' in line:
                instruct, cond = line.split(' if acc > ')
                cond_type = '>'
            elif '<' in line:
                instruct, cond = line.split(' if acc < ')
                cond_type = '<'
            else: 
                instruct, cond, cond_type  = line, 0, None
            if ' + ' in instruct:
                _, arg = instruct.split(' + ')
                opp_type = '+'
            elif ' - ' in instruct:
                arg, _ = instruct.split(' - ')
                opp_type = '-'
            else:
                raise Exception('not parsed correctly')
            cond = int(cond)
            arg = int(arg)
            res.append((opp_type, arg, cond_type, cond))
    return res


def main():
    input = parse_input(INPUT_PATH)

    p1_sol = run_accumulator(input, 2026)
    p2_sol = run_inverted_accumulator_fast(input, 2026)

    print(p1_sol)
    print(p2_sol)


if __name__ == "__main__":
    main() 