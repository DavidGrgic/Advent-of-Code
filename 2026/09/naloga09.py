# -*- coding: utf-8 -*-
"""
@author: David Grgic
"""
import math, copy, os, sys
import pandas as pd, numpy as np
#from collections import Counter
#from fractions import Fraction
#from itertools import permutations, combinations, product
#from functools import cache   # @cache
#import networkx as nx   # G = nx.DiGraph(); G.add_edges_from([('Start', 'B'), ('B', 'C'), ('Start', 'C'), ('C', 'End')]); nx.shortest_path(G, 'Start', 'End'); G.add_weighted_edges_from([('Start', 'B', 1.7), ('B', 'C', 0.6), ('Start', 'C', 2.9), ('C', 'End', 0.2)]); nx.shortest_path(G, 'Start', 'End', 'weight')
sys.path.append(os.path.abspath(os.path.join(os.path.dirname( __file__ ), '..')))
def plot(data, mapper: dict = {0: '.', 1: '#'}, default: dict = {set: 1, dict: 0}):
    if isinstance(data, set):
        data = {k: default[set] for k in data}
    if isinstance(data, dict):
        offset = tuple(int(min(i[j] for i in data.keys())) for j in range(2))
        img = np.zeros(tuple(int(max(i[j] for i in data.keys())-offset[j])+1 for j in range(2))).astype(int) + default[dict]
        img[tuple(tuple(int(i[j]-offset[j]) for i in data.keys()) for j in range(2))] = list(data.values())
        data = img
    print('\n'+'\n'.join([''.join(mapper.get(i,'?') for i in j) for j in data]))

def main():
    traces = {'|': ({'u': True, 'r': False, 'd': True, 'l': False}, 2),
             '-': ({'u': False, 'r': True, 'd': False, 'l': True}, 3),
             'F': ({'u': False, 'r': True, 'd': True, 'l': False}, 5),
             '7': ({'u': False, 'r': False, 'd': True, 'l': True}, 7),
             'L': ({'u': True, 'r': True, 'd': False, 'l': False}, 11),
             'J': ({'u': True, 'r': False, 'd': False, 'l': True}, 13)}
    dir_map = {'u': ('d', -1, 0), 'r': ('l', 0, 1)}
    dir_map |= {i: (k, -x, -y) for k, (i, x, y) in dir_map.items()}

    def inv_trace(value: dict) -> str:
        keys = {k for k, (v, _) in traces.items() if v == value}
        if len(keys) != 1:
            raise KeyError('No single value match.')
        return next(iter(keys))
    
    # Read
    data = {}
    with open('d.txt', 'r') as file:
        for x, ln in enumerate(file):
            ln = ln.replace('\n', '')
            for y, v in enumerate(ln):
                match v:
                    case '#':
                        data[(x, y)] = None
                    case '.':
                        data[(x, y)] = 0
                    case '|' | '-' | 'F' | '7' | 'L' | 'J':
                        data[(x, y)] = traces[v][0]
                    case _:
                        raise RuntimeError(f"Input '{v}' not supported.")

    # Part 1
    if True:
        dat=copy.deepcopy(data)
        while True:
            dat_ = copy.deepcopy(dat)
            todo = {k for k, v in dat.items() if v == 0}
            for x, y in todo:
                trace = {}
                free = {}
                for di, (iv, x_, y_) in dir_map.items():
                    tile = dat.get((x + x_, y + y_))
                    if tile:
                        trace[di] = free[di] = tile[iv]
                    else:
                        trace[di] = False
                        if tile is not None:
                            free[di] = True
                if sum(trace.values()) == 2:
                    dat[(x, y)] = trace
                elif sum(free.values()) == 2:
                    dat[(x, y)] = {d: free.get(d, False) for d in dir_map}
            if dat == dat_:
                break
        circ = {k: inv_trace(v) for k, v in dat.items() if v}
        if True:
            X, Y = (max(k[i] for k in circ) + 1 for i in range(2))
            print('\n'.join(''.join(circ.get((x, y), {None: '#', 0: '.', -1: ' '}.get(-1 if isinstance(d := data[(x, y)], dict) else d)) for y in range(Y)) for x in range(X)))
        times = {(x,y): (x + 1 + y * 1000)* traces[v][-1] for (x, y), v in circ.items()}
        print(f"A1: {sum(times.values())}")

    # Part 2
    dat=copy.deepcopy(data)
    print(f"A2: {0}")

if __name__ == '__main__':
    main()
