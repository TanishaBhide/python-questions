from tkinter import *
from Crop_recommendation import crop_prediction_model
import warnings
warnings.filterwarnings('ignore')
# Create the main window
window = Tk()
window.title("Experential Learning")
window.geometry("3500x1800")

#Background image
bg=PhotoImage(file='img.png')
w=bg.width()
h=bg.height()
window.geometry("%dx%d"%(w,h))
label_img=Label(window,image=bg)
label_img.place(x=0,y=0)


# Define function to get input values
def get_inputs():
    input1 = entry1.get()
    input2 = entry2.get()
    input3 = entry3.get()
    print(f"N value: {input1}, P value: {input2}, K value: {input3}")
    try:
        pred_value=crop_prediction_model(input1,input2,input3)
        output_label.config(text=f"Predicted crop : {pred_value}",font=('Public Sans',15,'bold'),justify='left',bg='#BEEFAC')
        #exec(crop_prediction_model(input1,input2,input3))
    except:
        print("\n")
        output_label.config(text="\n")
    #label.config(text=pred_value)
def delete_entry():
    entry1.delete(0,END)
    entry2.delete(0,END)
    entry3.delete(0,END)
    output_label.config(text=" ")

heading_label =Label(window, text="Crop Prediction", font=("Calibri", 46, "bold"),justify='center',bg='#E3F7F8')
heading_label.grid(row=0, column=0, columnspan=2, padx=50, pady=10)
# Create and place the labels and entry boxes
label1 = Label(window,font=('Public Sans',15), text="Enter Nitrogen value:",bg='#E3F7F8',justify='left',width=25)
label1.grid(row=3, column=0, padx=5, pady=10)

entry1 = Entry(window)
entry1.grid(row=3, column=1, padx=5, pady=10)

label2 = Label(window,font=('Public Sans',15), text="Enter Phosphorous value:",bg='#E3F7F8',justify='left',width=25)
label2.grid(row=4, column=0, padx=5, pady=10)

entry2 = Entry(window)
entry2.grid(row=4, column=1, padx=5, pady=10)

label3 = Label(window,font=('Public Sans',15), text="Enter Potassium value:",bg='#E3F7F8',justify='left',width=25)
label3.grid(row=5, column=0, padx=5, pady=10)

entry3 = Entry(window)
entry3.grid(row=5, column=1, padx=5, pady=10)

output_label=Label(window,justify='left',bg='#E3F7F8')
output_label.grid(row=7,column=0,columnspan=2,padx=5,pady=10)

# Create and place a button to get input values
button_submit = Button(window, text="Submit", command=get_inputs)
button_submit.grid(row=6, column=0, columnspan=3, pady=10)

button_clear=Button(window,text='Clear',command=delete_entry)
button_clear.grid(row=6,column=1,columnspan=3,pady=10)
# Run the application
window.mainloop()