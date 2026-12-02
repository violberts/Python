max_n = -float("inf")
count = 0
first = 0
last = 0
while (n := int(input())) != 0:
    count += 1
    if n > max_n:
        max_n = n
        first = count
        last = count
    elif n == max_n:
        last = count
print(first, last)
