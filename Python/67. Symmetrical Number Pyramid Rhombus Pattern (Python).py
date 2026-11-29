n=int(input())
if n<=0:
    print("Invalid Input")
else:
    for i in range(1,n+1):
        print("  "*(i-1),end="")
        for j in range(i,n+1):
            print(j,end=" ")
        for j in range(n-1,i-1,-1):
            print(j,end=" ")
        print()
    for i in range(n-1,0,-1):
        print("  "*(i-1),end="")
        for j in range(i,n+1):
            print(j,end=" ")
        for j in range(n-1,i-1,-1):
            print(j,end=" ")
        print()