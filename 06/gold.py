import copy

def parse(file_name):
    with open(file_name, "r") as f:
        data = f.read()
    data = data.split("\n")
    data_parsed = dict()
    for line in data:
        where = line.find("-")
        data_parsed[int(line[:where])] = [int(id) for id in line[where+1:].split(",")]
    return data_parsed

def print_2d(data):
    for row in data:
        print(row)
    print()

def fill_grid(corner, curr, which_layer, data, grid, grid_len, layers, filled):
    grid[which_layer][which_layer] = corner
    filled.add(corner)  
    grid[which_layer][which_layer+1] = curr
    filled.add(curr)
    x = which_layer + 1
    y = which_layer
    while x < grid_len - 1 - which_layer:
        for candidate in data[curr]:
            if candidate in layers[which_layer] and candidate not in filled:
                curr = candidate
                x += 1
                grid[y][x] = curr
                filled.add(curr)
                break
    while y < grid_len - 1 - which_layer:
        for candidate in data[curr]:
            if candidate in layers[which_layer] and candidate not in filled:
                curr = candidate
                y += 1
                grid[y][x] = curr
                filled.add(curr)
                break
    while x > 0 + which_layer:
        for candidate in data[curr]:
            if candidate in layers[which_layer] and candidate not in filled:
                curr = candidate
                x -= 1
                grid[y][x] = curr
                filled.add(curr)
                break
    while y > 1 + which_layer:
        for candidate in data[curr]:
            if candidate in layers[which_layer] and candidate not in filled:
                curr = candidate
                y -= 1
                grid[y][x] = curr
                filled.add(curr)
                break

def alg(file_name):
    data = parse(file_name)
    data_ = copy.copy(data)
    for v in data:
        for u in data[v]:
            if u not in data_:
                data_[u] = [v]
            elif v not in data_[u]:
                data_[u].append(v)

    data = data_
    n = max(data.keys()) + 1
    four_deep_count = [[i, len(data[i]) if i in data else 0] for i in range(n)]

    layer_count = int(len(data.keys()) ** 0.5) // 2 + 1
    layers = [[] for _ in range(layer_count)]
    counted = set()
    corners = set()
    for v, cnt in four_deep_count:
        if v not in data: continue
        if cnt == 2 or cnt == 3:
            layers[0].append(v)
            counted.add(v)
            if cnt == 2:
                corners.add(v)

    for layer_id in range(1, layer_count):
        last_layer = layers[layer_id - 1]
        for v in last_layer:
            for u in data[v]:
                if u not in counted:
                    layers[layer_id].append(u)
                    counted.add(u)

    """
    ID 1 - 47, 30
    ID 2 - 29, 59
    ID 3 - 56, 35
    """
    id_map = dict()
    id_map[1] = (47, 30)
    id_map[2] = (29, 59)
    id_map[3] = (56, 35)

    grid_len = int(len(data.keys()) ** 0.5)
    corner = corners.pop()
    grid = [[None for _ in range(grid_len)] for _ in range(grid_len)]
    filled = set()
    new_corner = corner
    for layer in range(layer_count - 1):
        for v in data[new_corner]:
            if v not in filled and v in layers[layer]:
                new_curr = v
                break
        fill_grid(new_corner,new_curr, layer,  data, grid, grid_len, layers, filled)
        for v in data[new_curr]:
            if v not in filled and v in layers[layer+1]:
                new_corner = v
                break

    where = dict()
    for i in range(grid_len):
        for j in range(grid_len):
            if grid[i][j] in [1, 2, 3, 2026]:
                where[grid[i][j]] = (i, j)
    print(id_map)
    print(where)

alg("input.txt")
                