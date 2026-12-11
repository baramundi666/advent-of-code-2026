import itertools

def parse(file_name):
    with open(file_name, "r") as f:
        data = f.read()
    data_parsed = data.split(" ")
    return data_parsed


def handle_op(acc, op):
    if op[1] == "*":
        return acc * int(op[2:-1])
    if op[1] == "/":
        return acc // int(op[2:-1])
    if op[1] == "o":
        return int(oct(acc)[2:])
    if op[1] == "b":
        return acc // 10
    where = op.find("-")
    if where == -1:
        return int(str(acc) + op[1:-1])
    return int(str(acc).replace(op[1:where],op[where+2:-1]))

def alg(file_name):
    data = parse(file_name)
    variations = itertools.product(data, repeat=3)
    outcomes = set()
    for variation in variations:
        acc = 0
        for i in range(3):
            acc = handle_op(acc, variation[i])
        outcomes.add(acc)

    result = sum(outcomes)

    return result

result = alg("example.txt")
assert result == 4268, result
print(alg("input.txt"))
                