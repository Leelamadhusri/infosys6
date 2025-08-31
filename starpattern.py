n=5
print("Right angled triangle")
for i in range(1,n+1):
    for j in range(i):
        print("*",end=' ')
    print()
t=5
print("Hallow Square")
for k in range(t):
    for y in range(t):
        if k==0 or k==t-1 or y==0 or y==t-1:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
