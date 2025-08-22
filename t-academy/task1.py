
n = int(input())
a = [int(x) for x in input().split()]

approaches = []
current_length = 0
    
for i in range(n):
    if i == 0:
        current_length = 1
    else:
        if a[i] > a[i-1]:
            current_length += 1
        else:
            approaches.append(current_length)
            current_length = 1

approaches.append(current_length)
    
print(len(approaches))
print(" ".join(map(str, approaches)))

