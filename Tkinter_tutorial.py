from tkinter import *
def click():
    print("Submitted")
def display():
    if(x.get()==1):
        print("You agreed")
    else:
        print("You disagreed:(")
def order():
    if(x.get()==0):
        print("You ordered Pizza")
    elif(x.get()==1):
        print("You ordered burger")
    elif(x.get()==2):
        print("You ordered fries")
    else:
        print("wrong")
window=Tk()
#photo=PhotoImage(file='th.jpeg')
window.geometry("720x720")
window.title("First sample project using Tkinter")
#window.config(background='yellow')
x=IntVar()
#button 
'''button=Button(window,
              text="Click me",
              command=click,
              font=("Comic Sans",30),
              fg="white",
              bg='blue',
              activeforeground='white',
              activebackground='blue',
              #state=DISABLED to disable clicking of this button)
button.pack()'''

#label 
'''label=Label(window,
            text="Hello World",
            relief=RAISED,#for frame
            bd=10,
            padx=20,
            pady=10,
            bg='black',
            fg='#00FF00',
            font=('Arial',40,'bold'),
            #image=photo,
            compound='bottom')
label.pack()
#label.place(x=100,y=100)'''

#entrybox
'''def submit():
    username=entry.get()
    print("Hello "+ username)
    entry.config(state=DISABLED)#disabled after entering text once
def delete_fun():
    entry.delete(0,END)#deleting characters from 0th index to end
def backspace():
    entry.delete(len(entry.get())-1,END)
    
entry=Entry(window,
            font=('Comic Sans',30),
            fg='#00FF00',
            bg='black',
            show="*")#to show text as **** as used in passwords
entry.insert(0,'Spongebob')#for default text in entrybox
entry.pack(side=LEFT)

submit_button=Button(window,
                     text='submit',
                     command=submit)
submit_button.pack(side=RIGHT)

delete_button=Button(window,
                     text='delete',
                     command=delete_fun)
delete_button.pack(side=RIGHT)

backspace_button=Button(window,
                        text='backspace',
                        command=backspace)
backspace_button.pack(side=RIGHT)'''

#checkbutton
'''x=IntVar()#stores 1/0 by default,u can use StringVar() or BooleanVar()
check_button=Checkbutton(window,
                         text="I agree",
                         variable=x,
                         onvalue=1,
                         offvalue=0,
                         command=display,
                         font=("Comic Sans",30),
                         fg="#00FF00",
                         bg="black",
                         activeforeground="#00FF00",
                         activebackground="black",
                         padx=25,
                         pady=10)
check_button.pack()'''

#radiobutton
'''food=['pizza','burger','fries']
x=IntVar()
for i in range (len(food)):
    radio=Radiobutton(window,
                      text=food[i],
                      variable=x,#groups radio buttons
                      value=i,#allows choosing only 1 option
                      padx=25,
                      pady=10,
                      font=('Impact',30),
                      indicatoron=0,#eliminate circle indicators
                      width=375,
                      command=order)
    radio.pack(anchor=W)'''

#scale creation
'''def submit():
    print("Temperature is " + str(scale.get())+ " degrees celsius")
scale=Scale(window,
            from_=0,
            to=100,
            length=600,
            orient=HORIZONTAL,
            font=('Consolas',30),
            tickinterval=10,
            resolution=5)
button=Button(window,
              text="submit",
              command=submit)
#scale.set(and integer number within range)
button.pack()
scale.pack()'''

#list box
'''def submit():
    food=[]
    for index in listbox.curselection():
        food.insert(index,listbox.get(index))
    print("You ordered:")
    for index in food:
        print(index)
    #print("Item/s are: \n" + listbox.get(listbox.curselection()))
def add():
    listbox.insert(listbox.size(),entrybox.get())
    listbox.config(height=listbox.size())
    
listbox=Listbox(window,
                bg='#f7ffde',
                font=('Constantia',25),
                width=12,
                selectmode=MULTIPLE)
listbox.insert(1,'Pizza')
listbox.insert(2,'Pasta')
listbox.insert(3,'Lasagne')
listbox.insert(4,'Garlic bread')
listbox.insert(5,'Stroganoff')

entrybox=Entry(window)
entrybox.pack()

listbox.config(height=listbox.size())#dynamic adjustment of size
submitbutton=Button(window,
                    text='Submit',
                    font=('Arial',20),
                    command=submit,
                    bg='#00ff00',
                    fg='black')
addbutton=Button(window,
                 text='Add',
                 font=('Arial',20),
                 command=add,
                 bg='#00ff00',
                 fg='black')

addbutton.pack()
submitbutton.pack()
listbox.pack()'''

#messagebox

window.mainloop()
