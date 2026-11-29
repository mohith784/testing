a=int(input())
b=int(input())
count=0
    if count==0:
        print("NO NUMBERS")
if a>b:
    print("INVALID RANGE")
else:
    for i in range(a,b+1):
        if i%2==0:
            count=count+1
    else:
        print(count)