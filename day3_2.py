def best_k_digits(line: str, k: int) -> str:
    line = line.strip()
    n = len(line)
    remove = n - k          # how many digits we are allowed to remove
    stack = []

    for ch in line:
        # while we can still remove, and the last digit is smaller than current,
        # pop it to make the overall number bigger
        while remove > 0 and stack and stack[-1] < ch:
            stack.pop()
            remove -= 1
        stack.append(ch)

    # If we didn't remove enough, cut from the end
    if remove > 0:
        stack = stack[:-remove]

    # Ensure exactly k digits (safety, though it should already be k)
    return "".join(stack[:k])


with open("input3.txt", "r") as f:
    lines = f.read().strip().split("\n")

TOTAL_DIGITS = 12
result = 0

for line in lines:
    if not line.strip():
        continue
    best = best_k_digits(line, TOTAL_DIGITS)
    result += int(best)

print(result)
