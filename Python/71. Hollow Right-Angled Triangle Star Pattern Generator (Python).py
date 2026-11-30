n=int(input())
if n<=0:
    print("Invalid Input")
else:
    for i in range(1,n+1):
        for j in range(1,i+1):
            if i==j or i==n or j==1:
                print("*",end=" ")
            else:
                print(" ",end=" ")
        print()