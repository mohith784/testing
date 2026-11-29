n=int(input())
n1=int(input())
count=0
if n>n1:
    print("INVALID INPUTS")
else:
    for i in range(n,n1+1):
        if i%2==0:
            count=count+1
            if count%2==1:
                print(i,end=" ")
    if count==0:
        print("NO NUMBERS")