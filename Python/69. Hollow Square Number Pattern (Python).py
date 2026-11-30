n=int(input())
c=1
if n<=0:
    print("Invalid Input")
else:
    for i in range(1,n+1):
        for j in range(1,n+1):
            
            if i==1 or i==n or j==1 or j==n:
                print(f"{c:02d}",end=" ")
                c+=1
            else:
                print(" ",end="  ")
        print()
        