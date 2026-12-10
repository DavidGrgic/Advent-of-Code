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
    data = []
    with open('t.txt', 'r') as file:
        for l, ln in enumerate(file):
            ln = ln.replace('\n', '')
            data.append(ln.split(': '))
    data = {k.split(' ')[-1].casefold(): v if i < 1 else int(v) for i, (k, v) in enumerate(data)}
    
    # Part 1
    if True:
        dat = list(data['seed'])
        ln = data['start'] + data['length']
        n = 0
        while len(dat) < ln:
            n += 1
            dat.extend(dat[n-1:2*n-1][::-1])
        pas = ''.join(dat[(i := data['start'] - 1): i + data['length']])
        print(f"A1: {pas}")

    def cycle(seq: list) -> tuple[int, int, list] | None:
        """
        Find (start_index, period, pattern) for the earliest repeating cycle in seq.
        Returns None if no repeating cycle of period >= 1 is found.
        Requires at least 2 full repetitions of the pattern to avoid false positives.
        """
        n = len(seq)
        if n < 2:
            return None
        # Search shortest period first, then earliest start index
        for period in range(1, n // 2 + 1):
            for start in range(0, n - 2 * period + 1):
                # Must repeat at least twice to be credible
                if seq[start : start + period] != seq[start + period : start + 2 * period]:
                    continue
    
                # Verify all remaining elements match the cycle
                if all(
                    seq[i] == seq[start + ((i - start) % period)]
                    for i in range(start + 2 * period, n)
                ):
                    pattern = seq[start : start + period]
                    return start, period, pattern
        return None

    # Part 2
    start = 100000000000000 + data['start']
    n = 0
    while True:
        n += 1
        dat.extend(dat[n-1:2*n-1][::-1])
        if n % 1000 == 0:
            result = cycle(dat)
            if result:
                break
    print(f"A2: {0}")

if __name__ == '__main__':
    main()
