### ADVENT OF CODE 2026

## DAY 3
import numpy as np 


with open('d3.txt', 'r') as f:
    lines = f.read().splitlines()

coords = []
for i, l in enumerate(lines):
    for j, char in enumerate(l):
        if char == "#":
            coords.append((i, j))
coords = set(coords)
print(coords)

ans = 0
for elt in coords :
    for elt2 in coords :
        if elt2[0] == elt[0] and not elt2 == elt:
            d = np.abs(elt2[1] - elt[1])
            new_elt = (elt[0] + d, elt[1])
            new_elt2 = (elt2[0] + d, elt2[1])
            if new_elt in coords and new_elt2 in coords :
                ans = ans + 1
ans = ans //2
print(ans)


ans_diag = ans
# PART TWO
for elt in coords :
    for elt2 in coords :
        if elt[0] < elt2[0] and elt[1] < elt2[1] :
            dx = elt2[0] - elt[0]
            dy = elt2[1] - elt[1]
            new_elt = (elt[0] + dy, elt[1] - dx)
            new_elt2 = (elt2[0] + dy, elt2[1] - dx)
            if new_elt in coords and new_elt2 in coords :
                ans_diag = ans_diag + 1

print(ans_diag)