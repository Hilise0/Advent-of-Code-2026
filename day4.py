### ADVENT OF CODE 2026

## DAY 4

with open("./d4.txt", "r") as f:
    barcodesList = f.read().splitlines()
joinedList = ["".join(barcodesList)]

ans = 0
for elt in joinedList :
    if set(elt) == {"?"} :
        ans += 1
    else:
        for k in range(1,len(elt)+1):
            valid=True
            for i in range(k): 
                letter = elt[i]
                for j in range(i, len(elt), k):
                    if letter == elt[j] or elt[j] == '?':
                        continue
                    elif letter == "?":
                        letter = elt[j]
                    else:
                        valid = False
                        break
                if not valid:
                    break
            if valid:
                ans = k
                break
print(ans)
