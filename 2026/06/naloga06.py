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
    data = {}
    with open('d.txt', 'r') as file:
        for l, ln in enumerate(file):
            ln = ln.replace('\n', '')
            da = ln.split('-')
            k = int(da[0])
            conn = {int(i) for i in da[-1].split(',')}
            data.update({k: data.get(k, set()) | conn} |
                        {c: data.get(c, set()) | {k} for c in conn})

    def push(nxt):
        lokacija.update({nxt: (max([i for i, c in lokacija.values() if c == col] + [-1]) + 1, col)})

    corner, edge, middle = ({k for k, v in data.items() if len(v) == n} for n in range(2, 5))
    lokacija = {next(iter(corner)): (0, 0)}
    next_ = next(iter(data[next(iter(lokacija))]))
    col = min(i for _, i in lokacija.values())
    while True:  # Do grid
        while True:  # Do column
            push(next_)
            candidates = data[next_] - set(lokacija)
            # Select candidate with most already to grid connected sides
            candidates = {i: ({j for j in data[i] if j in lokacija} - {next_}, data[i]) for i in candidates}
            candidates = sorted(candidates.items(), key = lambda x: (len(x[-1][0]), -len(x[-1][-1])), reverse = True)
            if not candidates:
                break
            candidates = next(iter(candidates))[0]
            if len(data[candidates]) < len(data[next_]): # Corner or edge candidate
                push(candidates)
                break
            next_ = candidates
        next_ = next(iter(k for k, (r, c) in lokacija.items() if r == 0 and c == col))
        next_ = data[next_] - set(lokacija)
        if not next_:
            break
        next_ = next(iter(next_))
        col += 1

    def transform(zem, rot: int, flip: bool):
        zem_ = zem.copy()
        for i in range(rot):
            zem_ = np.rot90(zem_)
        if flip:
            zem_ = np.flip(zem_, 1)
        return zem_

    def loc(zem, value):
        return tuple(int(j[0]) for j in np.asarray(zem == value).nonzero())
    
    plus = lambda a, b: tuple(i+j for i, j in zip(a, b))

    # Part 1
    if True:
        zemljevid = {v: k for k, v in lokacija.items()}
        X, Y = (max(j[i] for j in zemljevid)for i in range(2))
        print(f"A1: {zemljevid[(X // 2, Y // 2)]}")

    # Part 2
    zemlja = pd.Series(zemljevid).unstack().sort_index(axis=0).sort_index(axis=1).values
    if len(data) > 10:
        absolute = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
        target = 2026
    else:
        absolute = {1: (11, 20), 2: (10, 22), 3: (12, 20)}
        target = 7
    reference = next(iter(absolute))
    ok = False
    for rotate in range(4):
        for flip in (False, True):
            zemlja_ = transform(zemlja, rotate, flip)
            absolute_ = {i: loc(zemlja_, i) for i in absolute}
            diff = tuple(a-b for a, b in zip(absolute[reference], absolute_[reference]))
            absolute_ = {k: plus(v, diff) for k, v in absolute_.items()}
            if absolute == absolute_:
                ok = True
                break
        if ok:
            break
    p2 = ','.join(str(i) for i in plus(loc(zemlja_, target), diff))
    print(f"A2: {p2}")

if __name__ == '__main__':
    main()
