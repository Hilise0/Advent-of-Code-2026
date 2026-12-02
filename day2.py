### ADVENT OF CODE 2026

## DAY 2
import copy
import numpy as np

with open("./d2.txt", "r") as f:
    waypoints = f.readline().strip()

colors = ["r", "o", "y", "g", "b", "v"]
index = [6, 1, 2, 3, 4, 5,]
# waypoints = "rybryb"

dictList = dict(zip(colors, index))
value = [6]
for elt in waypoints :
    value.append(dictList[elt])

value2 = copy.deepcopy(value)
print(value, value2)
del value2[0]
value.pop()
print(value, value2)

trueValue = (np.array(value2) - np.array(value))
listValue = trueValue.tolist()

answer = 0
for elt in trueValue :
    if elt <= 0 :
        elt = elt + 6
    print(elt)
    answer = answer + elt

print(listValue,answer)

# PART TWO
value = [6]
for elt in waypoints :
    value.append(dictList[elt])

value.sort(reverse=True)
value2 = copy.deepcopy(value)
print(value, value2)
del value2[0]
value.pop()
print(value, value2)

trueValue = (np.array(value2) - np.array(value))
listValue = trueValue.tolist()

answer = 0
for elt in trueValue :
    if elt <= 0 :
        elt = elt + 6
    print(elt)
    answer = answer + elt

print(listValue,answer)