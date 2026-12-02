n=int(input())
a=1
b=1
for i in range(n):
    print(a, end=" ")
# Способ I
    # a, b = b, a + b
# Способ II
    s=a+b
    a=b
    b=s

