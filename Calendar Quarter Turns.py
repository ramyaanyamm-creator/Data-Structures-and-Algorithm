A = [list(input().strip()) for _ in range(3)]
for _ in range(3):
    input()
T = [list(input().strip()) for _ in range(3)]
def rotate(matrix):
    return [list(row) for row in zip(*matrix[::-1])]
for turns in range(4):
    if A == T:
        print(turns)
        break
    A = rotate(A)
else:
    print(-1)
