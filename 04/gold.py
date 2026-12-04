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
    return "".join(data_parsed) + data[n-1]


def alg(file_name):
    data = parse(file_name)
    letters = ['r', 'o', 'y', 'g', 'b', 'v']
    barcode = data
    barcode_len = len(barcode)
    unique_letters = set()
    for letter in letters:
        if letter not in unique_letters and letter in barcode:
            unique_letters.add(letter)

    unique_letters_len = len(unique_letters)

    for pattern_len in range(unique_letters_len, barcode_len+1):
        barcode_filled = list(barcode)
        wrong_pattern = False
        for i in range(pattern_len, barcode_len):
            if wrong_pattern: break
            barcode_letter = barcode_filled[i]
            if barcode_letter == "?": continue
            pattern_repeat = i // pattern_len
            for j in range(1, pattern_repeat+1):
                old_id = i - j * pattern_len
                if barcode_filled[old_id] == '?':
                    barcode_filled[i] = barcode_letter
                elif barcode_filled[old_id] != barcode_letter:
                    wrong_pattern = True
                    break
        if wrong_pattern: continue
        return pattern_len


result = alg("example_gold.txt")
assert result == 16, result
print(alg("input.txt"))
                