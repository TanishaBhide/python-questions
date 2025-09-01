with open("test1.txt",'w') as f:
    f.write("Hello everyone\n We are learning file I/O\n using Java.\n I like programming in Java")
with open("test1.txt",'r') as f:
    data=f.read()
    new_data=data.replace("Java","Python")
print(new_data)
with open("test1.txt","r")as f:
    data=f.read()
    if(data.find("learning")!=-1):
        print("Found")
    else:
        print("Not found")
def checkfor_line():
    word="learning"
    data=True
    line_no=1
    with open("test1.txt",'r') as f:
        while data:
            data=f.readline()
            if(data.find(word)!=-1):
                print(line_no)
                return
            else:
                line_no+=1
    return -1
checkfor_line()