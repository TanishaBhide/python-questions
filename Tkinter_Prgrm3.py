from tkinter import *

window=Tk()
window.title('∳ Golden Ratio')
def center_window(window):
    window.update_idletasks()
    width = window.winfo_width()*5
    height = window.winfo_height()*2
    screen_width = window.winfo_screenwidth()
    screen_height = window.winfo_screenheight()
    x = (screen_width - width) // 2
    y = (screen_height - height) // 2
    window.geometry(f"{width}x{height}+{x}+{y}")
    window['bg']='#103783'  #or try c6f8ff, ffc8c8, 9bf8f4, fbe9d7
    global dim
    dim=(x, y, width, height)

center_window(window)


#---------------------------------------------------------------------------------
'''FUNCTIONING OF KNOW MORE BUTTON'''
root=None

def restore():
    root.withdraw()
    
class New:
    def new_window(self):
        global root
        root=Tk()
        center_window(root)
        root.title('More about the Golden Ratio (∳)')
        root['bg']='#ebf4f5'
        string_info='''The Golden Ratio, often represented by the Greek letter φ (phi),
    is approximately equal to 1.61803398875.\n
    This unique number has fascinated mathematicians,
        artists, and scientists for centuries\n due to its aesthetic properties and
        frequent appearance in nature, art, and architecture.'''
        label_info=Label(root,
                     text=string_info, bg='#ebf4f5',
                     fg="#432371",##F1E7BB
                     font=('Helvetica',15,'bold'))
        space_label=Label(root)
        space_label.pack(padx=2, pady=5)
        label_info.pack(side='top', padx=2, pady=4)

        return_button=Button(root, text='Return to Main Program', font=('Helvetica',12,'bold'))
        return_button.pack(side='bottom')
        return_button['command']=restore    
        root.mainloop()
   
def instantiate():
    '''creates an instance of the class'''
    a=New()
    a.new_window()

#---------------------------------------------------------------------------------

#FUNCTIONING OF COMPUTE BUTTON
           
def calculate():
        try:
            ans = int(entrybox.get())  # Convert input to integer
            if ans < 3:
                raise ValueError  # Value must be >= 3
        except ValueError:
            value_box = Label(root, text="Enter a valid number (>=3)!", bg='#ebf4f5',
                              fg='#432371', font=('Helvetica', 15, 'bold'))
            value_box.pack(pady=10)
            entrybox.delete(0, END)  # Clear the current value
            entrybox.insert(0, "3")  # Insert a default value
            return

        fiblist=[0,1]
        for i in range(0,ans):
            fiblist.append(fiblist[-1]+fiblist[-2])
        fib_str=', '.join(map(str, fiblist))
        submit['state']='disabled'
        fib_label1=Label(root,bg='#ebf4f5',fg='#432371',font=('Helvetica',15,'bold'),text="Series are:")
        fib_label1.pack(pady=10)
        fib_label2=Label(root,bg='#ebf4f5',fg='#432371',wraplength=900,font=('Helvetica',17,'bold'),text=fib_str)
        fib_label2.pack(pady=10)
        gratio=[fiblist[i]/float(fiblist[i-1]) for i in range (2,len(fiblist))]
        gr_str=', '.join(map(str, gratio))
        gr_label=Label(root,bg='#ebf4f5',fg='#432371',font=('Helvetica',15,'bold'),text="Golden Ratio values are:")
        gr_label.pack(pady=10)
        gr=Label(root,bg='#ebf4f5',fg='#432371',wraplength=900,font=('Helvetica',17,'bold'),text=gr_str)
        gr.pack(pady=10)
        actual=Label(root,bg='#ebf4f5',fg='#432371',font=('Helvetica',17,'bold'),text="Actual value of Golden Ratio is:\n %f"%1.6180)
        actual.pack(pady=10)
        
        
root=None
entrybox=None
submit=None

class Further_New:
    def new_window(self):
        global root, entrybox, submit
        root=Tk()
        center_window(root)
        root.title('Computing the Golden Ratio (∳)')
        root['bg']='#ebf4f5'
        #to be checked here on
        label_entry=Label(root,text="Enter the number of terms:",bg='#ebf4f5',fg='#432371',font=('Helvetica',17,'bold'))
        label_entry.pack(pady=10)
        global entrybox
        entrybox=Entry(root)
        entrybox.pack(pady=5)
        # check insert here
        entrybox.insert(10,3)
        ans=entrybox.get()
        submit=Button(root, text='Submit',font=('Helvetica',15,'bold'))
        submit.pack(pady=5)
        submit['command']=calculate
        return_button=Button(root, text='Return to Main Program', font=('Helvetica',15,'bold'))
        return_button.pack(side='bottom')
        return_button['command']=restore    
        root.mainloop()
    

    
    pass
def instantiate2():
    #creates an instance of the class
    a=Further_New()
    a.new_window()
    
#---------------------------------------------------------------------------------


frame1=Frame(window,bg='#ebf4f5')
frame1.place(relx=0.1, rely=0.1, relwidth=0.8, relheight=0.8) 

label1=Label(frame1,text="THE GOLDEN RATIO",bg='#ebf4f5',fg='#432371',font=('Times New Roman',25,'bold'),)
label1.pack(side="top", padx=10, pady=10)
        
image=PhotoImage(file=r"C:\Users\Tanis\OneDrive\Desktop\Learnings\pic1.png")
button1=Button(frame1, image=image)
button1.pack()
button1['command']=instantiate

label2=Label(frame1, text='Click on the figure to know more!',bg='#ebf4f5',fg='#432371',font=('Helvetica',15,'bold'),)
label2.pack(padx=10, pady=10)

comp_button=Button(frame1, text='COMPUTE',bg='#ebf4f5',fg='#432371',font=('Helvetica',17,'bold'),)
comp_button.pack(side='bottom',padx=10, pady=10)
comp_button['command']=instantiate2

window.mainloop()