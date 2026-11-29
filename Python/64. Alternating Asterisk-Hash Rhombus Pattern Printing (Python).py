n=int(input())
if n<=0:
    print("Invalid Input")
else:
    for i in range(1,n+1):
        print(" "*(n-i),end="")
        for j in range(1,i+1):
            if i % 2==0:
                print("#",end=" ")
            else:
                print("*",end=" ")
        print()
    for i in range(n-1,0,-1):
        print(" "*(n-i),end="")
        for j in range(1,i+1):
            if i % 2==0:
                print("#",end=" ")
            else:
                print("*",end=" ")
        print()