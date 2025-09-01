x=int(input("Enter a number to get its reverse:"))
new_num=0
while x!=0:
    last=x%10
    new_num=new_num*10+last
    x//=10#floor division
print("Reversed number is:",new_num)