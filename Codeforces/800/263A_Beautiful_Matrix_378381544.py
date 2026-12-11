
matrix = []


for i in range(5):
    row = list(map(int,input().split()))
    matrix.append(row)

position1 = 0
position2 = 0

for row in range(5):
    for col in range(5):
        if matrix[row][col] == 1:
            position1, position2 = row, col
            break
            


diff = abs(position1-2) + abs(position2-2)
print(diff)