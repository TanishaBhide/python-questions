x=int(input("Enter the ending number"))
count=0
n1,n2=0,1
if(x<0):
    print("Invalid")
elif(x==1):
    print("Sum is=1")
else:
    while x>count :
        print(n1)
        nth=n1+n2 #update next value
        n1=n2
        n2=nth
        count+=1 
