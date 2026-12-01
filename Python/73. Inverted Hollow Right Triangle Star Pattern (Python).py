n=int(input())
if n<=0:
    print("Invalid Input")
else:
    for i in range(n,0,-1):
        for j in range(1,i+1):
            if i==n or j==1 or i==j:
                print("*",end=" ")
            else:
                print("  ",end="")
        print()