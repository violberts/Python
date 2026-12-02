max_n=-float("inf")
max_a=-float("inf")
while (n := int(input()))!=0:
    if n>max_n:
        max_a=max_n
        max_n=n
    else:
        if n>max_a:
            max_a=n
print(max_a)
