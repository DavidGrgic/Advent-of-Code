# -*- coding: utf-8 -*-
"""
@author: David Grgic
"""
import math, copy, os, sys
import pandas as pd, numpy as np
from collections import Counter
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
    way='roygbv'
    data = []
    with open('d.txt', 'r') as file:
        for l, ln in enumerate(file):
            data = ln.replace('\n', '')

    def dist(cur, nxt):
        idx_c = way.index(cur)
        idx_n = way.index(nxt)
        return idx_n - idx_c + (len(way) if idx_n <= idx_c else 0)


    # Part 1
    if True:
        p1 = 0
        cur = 'r'
        for nxt in data:
            p1 += dist(cur, nxt)
            cur = nxt
        print(f"A1: {p1}")

    # Part 2
    dat=Counter(data)
    p2 = 0
    cur = 'r'
    while True:
        if not sum(dat.values()):
            break
        dat[cur] -= 1
        if dat.get(cur):
            nxt = cur
        else:
            wy = ''.join(i for i in way if dat.get(i) or i == cur)
            nxt = wy[wy.index(cur)-1]
        p2 += dist(cur, nxt)
        cur = nxt
    print(f"A2: {p2}")

if __name__ == '__main__':
    main()
