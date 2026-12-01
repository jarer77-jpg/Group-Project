import random
OG_List = [663510.3664,688,190.99,713,152.00,648,589.02,753969.8,755800.0832,638841.4597,714,317.94,728556.8609,638613.3665,653008.0912,765,352.44,712342.8418,655929.0026,9730174.262,826448.363,765404.5742,651486.358,754513.1175,765,307.94,786257.2317,766770.866,785523.9124,763491.3248,802796.6171,810446.5217,852995.8841]
print("Scrambled List 1",OG_List)
random.shuffle(OG_List)
#print(OG_List)
#Quick sort
def quick(self):
    if len(self) <= 1:
        return self
    pivot = self[0]
    left = [ x for x in self[1:] if x < pivot]
    right = [ x for x in self[1:] if x >= pivot]
    return quick(left) + [pivot] + quick(right)

OG_List = quick(OG_List)
print("Quicksort",OG_List)

#Merge sort
random.shuffle(OG_List)
print("Scrambled List 2",OG_List)
def mergeP(self):
    if len(self) <=1:
        return self
    
    middle = len(self)//2
    leftOG = mergeP(self[:middle])
    rightOG =mergeP(self[middle:])
    return mergeS(leftOG,rightOG)

def mergeS(L,R):
    sorted_OG = []
    i = 0
    j = 0
    while i < len(L) and j < len(R):
        if L[i]<= R[j]:
            sorted_OG.append(L[i])
            i += 1
        else:
            sorted_OG.append(R[j])
            j += 1
    sorted_OG.extend(L[i:])
    sorted_OG.extend(R[j:])
    return sorted_OG
print("Merge",mergeP(OG_List))

#Bubble Sort
random.shuffle(OG_List)
print("Scrambled List 3",OG_List)
n = len(OG_List)
print(n)
for i in range(n-1):
  for j in range(n-i-1):
    if OG_List[j] > OG_List[j+1]:
      OG_List[j], OG_List[j+1] = OG_List[j+1], OG_List[j]

print("Bubbble Sort",OG_List)


