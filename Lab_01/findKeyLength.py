phrase_len = 5

def getPossibleKeyLengths(ctext: str):
    possible_lengths = getMinimalGcds(repeatingDistances(ctext, phrase_len))
    return possible_lengths

from collections import defaultdict
def repeatingDistances(s: str, k:int) -> list[int]:
    """ searches in s for repetitions of length k  """
    positions = defaultdict(list)
    for i in range(len(s)-k+1):
        positions[s[i:i+k]].append(i)
    dists: list[int] = []
    for pos_list in positions.values():
        if len(pos_list) > 1:
            dists.extend(pos_list[j]-pos_list[j-1] for j in range(1, len(pos_list)))
    return dists

from math import gcd

def getMinimalGcds(l:list[int]) -> list[int]:
    """ find all minimal GCDs of the numbers in l """
    gcds = []
    for i in range(len(l)):
        for j in range(i+1, len(l)):
            g = gcd(l[i], l[j])
            if g != 1 and g not in gcds:
                gcds.append(g)
    if len(gcds) == 0:
        return None
    gcds.sort()
    minimal_gcds = []
    for g in gcds:
        if not any(g%h==0 for h in minimal_gcds):
            minimal_gcds.append(g)
    return minimal_gcds


import sys

def test():
    filename = sys.argv[1]
    full_path = 'ciphertexts/' + filename
    with open(full_path, 'r') as f:
        ctext=f.read()
    possible_keyLengths = getPossibleKeyLengths(ctext)
    print(possible_keyLengths)

if __name__ == '__main__':
    test()