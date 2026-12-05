# -*- coding: utf-8 -*-
"""
@author: David Grgic
"""
import math, copy, os, sys
import pandas as pd, numpy as np
#from collections import Counter
#from fractions import Fraction
from itertools import permutations, combinations, product
from functools import cache   # @cache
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
    data = []
    with open('d.txt', 'r') as file:
        for l, ln in enumerate(file):
            ln = ln.replace('\n', '')
            da = ln.split()
            data += [d[1:-1] for d in da]

    def push(display: int, button: str) -> int:
        if 'bksp' == button:
            return display // 10
        elif 'oct' == button:
            return int(oct(display)[2:])
        elif '->' in button:
            f, t = (i for i in button.split('->'))
            return int(str(display).replace(f, t))
        elif '/' in button:
            d = int(button.split('/')[-1])
            return display // d
        elif '*' in button:
            m = int(button.split('*')[-1])
            return display * m
        else:
            s = int(button)
            return 10 * display + s
        
    # Part 1
    if True:
        p1 =set()
        N = 3
        for n in range(N + 1):
            for sequence in product(*((data,) * n)):
                disp = 0
                for p in sequence:
                    disp = push(disp, p)
                p1.add(disp)
        print(f"A1: {sum(p1)}")

    @cache
    def push4(display: int, button: str) -> int:
        display_ = push(display, button)
        if display_ >= 10**4:
            return display
        return display_

    # Part 2
    p2 = {0}
    while True:
        p2_ = p2.copy()
        p2 |= {push4(d, b) for d in p2 for b in data}
        if p2 == p2_:
            break
    print(f"A2: {sum(p2)}")

if __name__ == '__main__':
    main()
