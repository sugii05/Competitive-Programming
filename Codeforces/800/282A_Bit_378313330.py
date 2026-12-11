n = int(input())

val = 0

for i in range(n):
    line = input()
    if "+" in line:
        val += 1

    else:
        val -= 1
    

print(val)
