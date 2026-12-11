# -*- coding: utf-8 -*-
"""
@author: David Grgic
"""
import math, copy, os, sys
import pandas as pd, numpy as np
#from collections import Counter
#from fractions import Fraction
from itertools import permutations, combinations, product
#from functools import cache   # @cache
import networkx as nx   # G = nx.DiGraph(); G.add_edges_from([('Start', 'B'), ('B', 'C'), ('Start', 'C'), ('C', 'End')]); nx.shortest_path(G, 'Start', 'End'); G.add_weighted_edges_from([('Start', 'B', 1.7), ('B', 'C', 0.6), ('Start', 'C', 2.9), ('C', 'End', 0.2)]); nx.shortest_path(G, 'Start', 'End', 'weight')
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
    data = []
    dat = {}
    x = 0
    with open('t.txt', 'r') as file:
        for l, ln in enumerate(file):
            ln = ln.replace('\n', '')
            if ln == '': # Nov blok podatkov
                data += [dat]
                dat = {}
                x = 0
            dat.update({(x, y): v for y, v in enumerate(ln)})
            x += 1
    data += [dat]

    # Part 1
    region = []
    if True:
        p1 = []
        for dat in data:
            robots = set()
            shelters = set()
            edges = set()
            for (x, y), v in  dat.items():
                if v != '#':
                    if v == 'S':
                        shelters.add((x,y))
                    elif v == '@':
                        robots.add((x,y))
                    for x_, y_ in {(-1, 0), (1, 0), (0, -1), (0, 1)}:
                        if dat.get((xx := x + x_, yy := y + y_)) not in {'#', None}:
                            edges.add(tuple(sorted([(x, y), (xx, yy)])))
            conn = {j for i in edges for j in i}
            conn = {c: {p for e in edges if c in e for p in set(e) - {c}} for c in conn}
            region.append({'r': robots, 's': shelters, 'c': conn})
            G = nx.Graph()
            G.add_edges_from(edges)
            paths = {}
            for rob, she in product(robots, shelters):
                if nx.has_path(G, rob, she):
                    paths.update({rob: paths.get(rob, set() | {she})})
            short = {}
            for rob, shs in paths.items():
                short[rob] = {s: len(nx.shortest_path(G, rob, s))-1 for s in shs}
            short = [min(i.values()) for i in short.values()]
            p1.append(sum(short))
        print(f"A1: {math.prod(p1)}")

    # Part 2
    for reg in region:
        reg
    print(f"A2: {0}")

if __name__ == '__main__':
    main()
