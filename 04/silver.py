import itertools

def parse(file_name):
    with open(file_name, "r") as f:
        data = f.read()
    n = len(data)
    data_parsed = list()
    last = 0
    for i in range(n):
        if data[i] == '\n' or i == n - 1:
            data_parsed.append(data[last:i])
            last = i + 1
    data_parsed[-1] += data[n-1]
    return data_parsed


def alg(file_name):
    data = parse(file_name)
    n = len(data)
    letters = ['r', 'o', 'y', 'g', 'b', 'v']

    result = 0
    for i in range(n):
        barcode = data[i]
        barcode_len = len(barcode)
        unique_letters = set()
        for letter in letters:
            if letter not in unique_letters and letter in barcode:
                unique_letters.add(letter)

        unique_letters_len = len(unique_letters)
        found = False
        if unique_letters_len == 0:
            result += 1
            continue
        for pattern_len in range(unique_letters_len, barcode_len+1):
            if found: break
            variations = itertools.product(unique_letters, repeat=pattern_len)
            repeat_pattern = barcode_len // pattern_len
            rest_pattern = barcode_len % pattern_len
            for variation in variations:
                candidate = variation * repeat_pattern + variation[:rest_pattern]
                is_good = True
                for i in range(barcode_len):
                    if barcode[i] == '?':
                        continue
                    if barcode[i] != candidate[i]:
                        is_good = False
                        break
                if is_good: 
                    result += pattern_len
                    found = True
                    break

    return result

result = alg("example_silver.txt")
assert result == 16, result
print(alg("input.txt"))
                