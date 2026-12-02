old_n=-float("inf")
count=0
max_count=0
while (n := int(input()))!=0:
    if n==old_n:
        count+=1
    else:
        count=1
    if count>max_count:
        max_count=count
    old_n=n
print(max_count)
