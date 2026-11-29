a=int(input())
b=int(input())
if a<=0 and b<=0:
    print("Invalid Inputs")
elif a<=0:
    print("Given Row is Invalid.")
elif b<=0:
    print("Invalid STarTing value.")
elif b<2 or b>10:
    print("Given Starting is Invalid")
else:
    for i in range(1,a+1):
        for j in range(1,i+1):
            print(b,end=" ")
        b+=1
        print()
    for i in range(a,0,-1):
        for j in range(1,i+1):
            print(b,end=" ")
        
        b-=1
        print()