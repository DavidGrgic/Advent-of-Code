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
    loc = {}
    frm = {}
    btw = {}
    with open('d.txt', 'r') as file:
        for l, ln in enumerate(file):
            ln = ln.replace('\n', '')
            k, da = ln.split(' is ')
            if 'at' in da:
                loc.update({k: tuple(int(i) for i in da.split(' ')[-1].split(','))})
            elif 'from' in da:
                xy, k_ = da.split(' from ')
                frm.update({k: (k_,) + tuple(int(i) for i in xy.split(','))})
            elif 'between' in da:
                btw.update({k: tuple(i for i in da.split('between ')[-1].split(' and '))})
            else:
                raise RuntimeError

    # Part 1
    target = 'SHOVEL'
    vse = set(loc) | set(frm) | {i for i, _, _ in frm.values()} | set(btw) | {j for i in btw.values() for j in i}
    if True:
        dat=copy.deepcopy(loc)
        while True:
            todo = vse - set(dat)
            if not todo or target in dat:
                break
            for kk, (ref, x, y) in frm.items():
                if kk in todo and ref in dat:
                    dat.update({kk: (dat[ref][0] + x, dat[ref][1] + y)})
            for kk, (a, b) in btw.items():
                if kk in todo and a in dat and b in dat:
                    dat.update({kk: tuple((i+j) // 2 for i, j in zip(dat[a], dat[b]))})
        print(f"A1: {','.join(str(i) for i in dat[target])}")

    # Part 2
    target = 'X'
    dat=copy.deepcopy(loc)
    while True:
        dat_ = set(dat)
        for kk, (ref, x, y) in frm.items():
            if kk not in dat and ref in dat:
                dat.update({kk: (dat[ref][0] + x, dat[ref][1] + y)})
            if ref not in dat and kk in dat:
                dat.update({ref: (dat[kk][0] - x, dat[kk][1] - y)})
        for kk, (a, b) in btw.items():
            if kk not in dat and a in dat and b in dat:
                dat.update({kk: tuple((i+j) // 2 for i, j in zip(dat[a], dat[b]))})
            if a not in dat and kk in dat and b in dat:
                dat.update({a: tuple(2*i-j for i, j in zip(dat[kk], dat[b]))})
            if b not in dat and kk in dat and a in dat:
                dat.update({b: tuple(2*i-j for i, j in zip(dat[kk], dat[a]))})
        if set(dat) == dat_:
            break
    known = set(dat.values())
    if target in dat:
        print(dat[target])
    for x, y in known:
        for s in range(1, 5000):
            for k in range(1, 10):
                if all((x+i, y+j) in known for i, j in {(-s*k, -s), (s*k, -s), (-s*k, s), (s*k, s)}):
                    print(f"{x},{y}")
                if all((x+i, y+j) in known for i, j in {(-s, -s*k), (s, -s*k), (-s, s*k), (s, s*k)}):
                    print(f"{x},{y}")
            if all((x+i, y+j) in known for i, j in {(-s, 0), (s, 0), (0, -s), (0, s)}):
                print(f"{x},{y}")
    print(f"A2: {0}")

if __name__ == '__main__':
    main()
