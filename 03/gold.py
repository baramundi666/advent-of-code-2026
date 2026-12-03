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

def is_valid(point):
    x, y = point
    is_in_bounds = x >= 0 and x < side_a and y >= 0 and y < side_b
    is_on_grid = int(x) == x and int(y) == y
    return is_in_bounds and is_on_grid

result = 0
for i in range(side_a):
    for j in range(side_b):
        for k in range(side_a):
            for l in range(side_b):
                if i == k and j == l:
                    continue
                center = (i + k) / 2,  (j + l) / 2
                vec_diag = (k - i) / 2, (l - j)/ 2
                vec_diag_perp_1 = -vec_diag[1], vec_diag[0]
                vec_diag_perp_2 = vec_diag[1], -vec_diag[0]
                point_1 = center[0] + vec_diag_perp_1[0], center[1] + vec_diag_perp_1[1]
                point_2 = center[0] + vec_diag_perp_2[0], center[1] + vec_diag_perp_2[1]
                if is_valid(point_1) and is_valid(point_2):
                    if data_num[i][j] + data_num[k][l] + data_num[int(point_1[0])][int(point_1[1])] + data_num[int(point_2[0])][int(point_2[1])] == 4:
                        # print(i, j, end=" ")
                        # print(k, l, end=" ")
                        # print()
                        result += 1

print(result)
print(result/4)
print(result//4)
                