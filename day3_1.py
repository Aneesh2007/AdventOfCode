with open("input3.txt", "r") as f:
    input_str = f.read().strip().split("\n")

result = 0

for line in input_str:
    line = line.strip()
    if len(line) < 2:
        continue  # can't form a two-digit number

    max_res = -1  # since smallest possible is 11

    for i in range(len(line)):
        for j in range(i + 1, len(line)):
            d1 = int(line[i])
            d2 = int(line[j])
            value = 10 * d1 + d2   # two-digit number
            if value > max_res:
                max_res = value

    result += max_res

print(result)
