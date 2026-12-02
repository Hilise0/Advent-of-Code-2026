### ADVENT OF CODE 2026

## DAY 1

from collections import Counter
from math import prod

with open("./d1.txt", "r") as f:
    IdList = [int(l) for l in f.readlines()] 
'''
IdList = [57,57,55,57,76,78,57,45,43,78,43,76,43,78,57,45,57,76,43,43,76]
'''

dictList = Counter(IdList)

dictKeys = list(dictList.keys())
dictValue = dictList.values()
print(dictValue)

def fun(x):
    return dictList[x]

dictKeys.sort(reverse=True, key=fun)

part1 = prod(dictKeys[:3])

# PART TWO
part2 = prod(dictKeys[3:])
print(part2)