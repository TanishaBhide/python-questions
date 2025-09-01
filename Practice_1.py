def write():
    file=open("myfile.txt","w")
    para=input("Enter content:")
    file.write(para)
    file.close()
def read():
    with open("myfile.txt",'r') as f:
        data=f.read()
        print(data)
        print("Content in capitalised form:\n",data.title())
        print("Content in reversed form:\n",data[::-1])
        vow_count=0
        cons_count=0
        vow='aeiouAEIOU'
        cons='bcdfghjklmnpqrstvwxyzBCDFGHJKLMNPQRSTVWXYZ'
        for i in data:
            if i in vow:
                vow_count+=1
            elif i in cons:
                cons_count+=1
            else:
                continue
        print("Number of vowels:\t",vow_count)
        print("Number of consonants:\t",cons_count)
write()
read()
        
    
