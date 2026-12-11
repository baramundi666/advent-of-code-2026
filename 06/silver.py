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
    for v, cnt in four_deep_count:
        if v not in data: continue
        if cnt == 2 or cnt == 3:
            layers[0].append(v)
            counted.add(v)

    for layer_id in range(1, layer_count):
        last_layer = layers[layer_id - 1]
        for v in last_layer:
            for u in data[v]:
                if u not in counted:
                    layers[layer_id].append(u)
                    counted.add(u)

    result = layers[-1][0]
    return result


result = alg("example.txt")
assert result == 6, result
print(alg("input.txt"))
                