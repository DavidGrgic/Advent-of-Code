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
    # Read
    data = set()
    with open('d.txt', 'r') as file:
        for l, ln in enumerate(file):
            ln = ln.replace('\n', '')
            for i, c in enumerate(ln):
                if c == '#':
                    data.add((l, i))

    # Part 1
    if True:
        square = set()
        Y, X = (max(i[l] for i in data) for l in range(2))
        for y, x in data:
            for n in range(1, min(Y-y, X-x) + 1):
                fit = frozenset((y+j, x+i) for i in {0, n} for j in {0, n} if (y+j, x+i) in data)
                if len(fit) == 4:
                    square.add(fit)
        print(f"A1: {len(square)}")

    # Part 2
    square = set()
    Y, X = (max(i[l] for i in data) for l in range(2))
    for y, x in data:
        for n in range(1, min(Y-y, X-x) + 1):
            for r in range(-n, n):
                fit = frozenset((y+j, x+i) for j, i in {(0, 0), (r, n), (n, -r), (n+r, n-r)} if (y+j, x+i) in data)
                if len(fit) == 4:
                    square.add(fit)
    print(f"A2: {len(square)}")

if __name__ == '__main__':
    main()
