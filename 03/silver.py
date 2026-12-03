with open("input.txt", "r") as f:
    data_str = f.read()

n = len(data_str)
for i in range(n):
    if data_str[i] == '\n':
        side_a = i
        break

side_b = (n + 1) // (side_a + 1)
print(side_a, side_b)

data_num = [[0] * side_a for _ in range(side_b)]
for i in range(side_b):
    for j in range(side_a):
        if data_str[i + j * (side_a + 1)] == "#":
            data_num[i][j] = 1

result = 0
for i in range(side_a-1):
    for j in range(side_b-1):
        for k in range(i+1, side_a):
            for l in range(j+1, side_b):
                if i - k == j - l:
                    if data_num[i][j] + data_num[k][l] + data_num[i][l] + data_num[k][j] == 4:
                        result += 1

print(result)
                