import copy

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
    MAX = 10000
    op_reverse_map = dict()
    for i in range(MAX):
        op_reverse_map[i] = set()
    for i in range(MAX):
        for op in data:
            new = handle_op(i, op)
            if new < MAX:
                op_reverse_map[new].add(i)

    result = 0
    for i in range(MAX):
        print(i)
        prev_i_set = op_reverse_map[i]
        stack = copy.copy(prev_i_set)
        iter_max = 50000
        iter_cnt = 0
        while True:
            len_ = len(stack)
            if len_ == 0 or iter_cnt > iter_max:
                break
            if 0 in stack:
                result += i
                break
            prev = stack.pop()
            stack |= op_reverse_map[prev]
            iter_cnt += 1

    return result

result = alg("example.txt")
assert result == 35332647, result
print(alg("input.txt"))
                