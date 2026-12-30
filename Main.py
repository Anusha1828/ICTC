from tkinter import *
import tkinter
from tkinter import filedialog
from tkinter import simpledialog
from tkinter import ttk
from tkinter.filedialog import askopenfilename
import numpy as np
from sklearn.metrics import precision_score
from sklearn.metrics import recall_score
from sklearn.metrics import f1_score
import matplotlib.pyplot as plt
from sklearn.metrics import accuracy_score
from sklearn.preprocessing import LabelEncoder
from sklearn.preprocessing import StandardScaler
import pandas as pd

main = tkinter.Tk()
main.title("Developing Interdisciplinary Cyber Terminology Communication") #designing main screen
main.geometry("1000x1200")

global filename, dataset, normal, attack

def loadDataset():
    global filename, dataset
    filename = filedialog.askopenfilename(initialdir="Dataset")
    text.delete('1.0', END)
    text.insert(END,filename+" loaded\n\n")
    dataset = pd.read_csv(filename)
    text.insert(END,str(dataset))

def cleanDataset():
    text.delete('1.0', END)
    global dataset
    #converting non-numeric data to numeric values
    label_encoder = []
    columns = dataset.columns
    types = dataset.dtypes.values
    for i in range(len(types)):
        name = types[i]
        if name == 'object': #finding column with object type
            le = LabelEncoder()
            dataset[columns[i]] = pd.Series(le.fit_transform(dataset[columns[i]].astype(str)))#encode all str columns to numeric
            label_encoder.append(le)
    dataset.fillna(0, inplace = True)
    text.insert(END,str(dataset))

def analyseDataset():
    text.delete('1.0', END)
    global dataset, normal, attack
    normal = 0
    attack = 0
    data = dataset.values
    scaler = StandardScaler()
    data = scaler.fit_transform(data)
    for i in range(len(data)):#read all dataset rows and columns
        values = data[i,0:data.shape[1]]#extract values from each row
        cusum = np.cumsum(values)#apply cusum on dataset values
        entropy = np.nansum(cusum * np.log2(cusum))#apply cusum entropy to detect change in values, if there is no change then entropy will be less than 0 else high
        if entropy < 100:
            normal += 1
        else:
            attack += 1
    text.insert(END,"Interdisciplinary Cyber Dataset Analysing Completed\n\n")
    text.insert(END,"Dataset contains : "+str(data.shape[0])+"\n")
    text.insert(END,"Normal Records : "+str(normal)+"\n")
    text.insert(END,"Attack Records : "+str(attack))

def graph():
    global dataset, normal, attack
    labels = ['Normal', 'Attack']
    height = [normal, attack]
    bars = labels
    y_pos = np.arange(len(bars))
    plt.figure(figsize = (4, 3)) 
    plt.bar(y_pos, height)
    plt.xticks(y_pos, bars)
    plt.xlabel("Cyber Security Analysis Result Graph")
    plt.ylabel("Count")
    plt.xticks()
    plt.tight_layout()
    plt.show()

def close():
    main.destroy()
       
font = ('times', 16, 'bold')
title = Label(main, text='Developing Interdisciplinary Cyber Terminology Communication', justify=LEFT)
title.config(bg='lavender blush', fg='DarkOrchid1')  
title.config(font=font)           
title.config(height=3, width=120)       
title.place(x=100,y=5)
title.pack()

font1 = ('times', 13, 'bold')
uploadButton = Button(main, text="Upload Cyber Security Dataset", command=loadDataset)
uploadButton.place(x=10,y=100)
uploadButton.config(font=font1)

processButton = Button(main, text="Clean Dataset", command=cleanDataset)
processButton.place(x=330,y=100)
processButton.config(font=font1) 

analyseButton = Button(main, text="Analyse Data for Security", command=analyseDataset)
analyseButton.place(x=550,y=100)
analyseButton.config(font=font1) 

visualizeButton = Button(main, text="Visualize Normal & Attack Records", command=graph)
visualizeButton.place(x=10,y=150)
visualizeButton.config(font=font1)

exitButton = Button(main, text="Exit", command=close)
exitButton.place(x=330,y=150)
exitButton.config(font=font1)


font1 = ('times', 12, 'bold')
text=Text(main,height=22,width=140)
scroll=Scrollbar(text)
text.configure(yscrollcommand=scroll.set)
text.place(x=10,y=200)
text.config(font=font1)

main.config(bg='light coral')
main.mainloop()
