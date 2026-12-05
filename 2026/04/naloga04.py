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
            data += [ln]

    def instruction(barcode):
        length = len(barcode)
        l = len(set(barcode))
        while l < length:
            harmonic = barcode[:l] * ((length - 1) // l + 1)
            if barcode == harmonic[:length]:
                break
            l += 1
        return l

    def variant(barcode, codes):
        missing = {i for i, v in enumerate(barcode) if v == '?'}
        missing = {i: j for j, i in enumerate(missing)}
        for miss in product(*((codes,) * len(missing))):
            yield ''.join(miss[missing[i]] if i in missing else v for i, v in enumerate(barcode))

    def scaner(barcode: str) -> int:
        codes = {i for i in barcode if i != '?'}
        if not codes:  # All ?, any single colour is fine
            return 1
        return min(instruction(bar) for bar in variant(barcode, codes))

    def scaner_fast(barcode: str) -> int:
        for l in range(max(len({i for i in barcode if i != '?'}), 1), len(barcode) + 1):
            chunks = [barcode[i:i+l].ljust(l, '?') for i in range(0, len(barcode), l)]
            if all(len(set(c)-{'?'}) <= 1 for c in zip(*chunks)):
                break
        return l

    # Part 1
    if True:
        p1 = []
        for barcode in data:
            p1.append(scaner(barcode))
        print(f"A1: {sum(p1)}")

    # Part 2
    barcode = ''.join(data)
    p2 = scaner_fast(barcode)
    print(f"A2: {p2}")

if __name__ == '__main__':
    main()
