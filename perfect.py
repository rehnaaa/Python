num=int(input("Enter a number:"))
c=0
for i in range(1,num):
    if(num%i==0):
        c+=i
if(num==c):
    print("perfect number")
else:
    print("not perfect number")
