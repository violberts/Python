max_n=-float("inf")
count=0
while (n := int(input()))!=0:
    if n>max_n:
        max_n=n
        count=1
    elif n==max_n:
        count+=1
print(count)

