from tkinter import *
from Memory import *

cav = Tk()
cav.title("Country Data")


name = StringVar()
geo  = IntVar()
capc = IntVar()

rename = StringVar()
recap = StringVar()
recon = StringVar()
resub = StringVar()
def reg1():
    def finreg1():
        renm = rename.get()
        recp = recap.get()
        recn = recon.get()
        resb = resub.get()
        if renm !="" and recp !="" and recn !="" and resb !="":
             sv = open("Memory.py","a")
             sv.write("\ncap['{}']= '{}'\ncon['{}']= '{}'\nsub['{}']= '{}'".format(str(renm),str(recp),str(renm),str(recn),str(renm),str(resb)))
             sv.close()
             Label(text="Successfully Registerd!!",fg="Dark Orange").grid(row=4,column=0,sticky=W)
             cav.destroy()
        else:
             Label(text="Unable to Register",fg="red").grid(row=4,column=0,sticky=W)
             Label(text=":").grid(row=4,column=2,sticky=W)
             Button(text="Quit",fg="White",bg="Dark Red",width=10,command=cav.destroy).grid(row=4,column=3,sticky=W)

        
        

   

    Label(text="").grid(row=5,column=0,sticky=W)
    Label(text="Enter Country : ",fg="Blue").grid(row=6,column=0,sticky=W)
    Entry(textvariable=rename).grid(row=6,column=1,sticky=W)

    Label(text="Enter Capital City : ",fg="Blue").grid(row=7,column=0,sticky=W)
    Entry(textvariable=recap).grid(row=7,column=1,sticky=W)

    Label(text="Enter Continent : ",fg="Blue").grid(row=8,column=0,sticky=W)
    Entry(textvariable=recon).grid(row=8,column=1,sticky=W)

    Label(text="Enter Sub Continent : ",fg="Blue").grid(row=9,column=0,sticky=W)
    Entry(textvariable=resub).grid(row=9,column=1,sticky=W)

    Label(text=":").grid(row=9,column=2,sticky=W)
    Button(text="Save",fg="White",bg="Dark Green",width=10,height=1,command=finreg1).grid(row=9,column=3,sticky=W)

def reg2():
    def finreg2():
        renm = rename.get()
        recp = recap.get()
        recn = recon.get()
        resb = resub.get()
        if renm !="" and recp !="" :
             sv = open("Memory.py","a")
             sv.write("\ncap['{}']= '{}'".format(str(renm),str(recp)))
             sv.close()
             Label(text="Successfully Registerd!!",fg="Dark Orange").grid(row=4,column=0,sticky=W)
             cav.destroy()
        else:
             Label(text="Unable to Register",fg="red").grid(row=4,column=0,sticky=W)
             Label(text=":").grid(row=4,column=2,sticky=W)
             Button(text="Quit",fg="White",bg="Dark Red",width=10,command=cav.destroy).grid(row=4,column=3,sticky=W)

        
        

   

    Label(text="").grid(row=5,column=0,sticky=W)
    Label(text="Enter Country : ",fg="Blue").grid(row=6,column=0,sticky=W)
    Entry(textvariable=rename).grid(row=6,column=1,sticky=W)

    Label(text="Enter Capital City : ",fg="Blue").grid(row=7,column=0,sticky=W)
    Entry(textvariable=recap).grid(row=7,column=1,sticky=W)

    Label(text=":").grid(row=7,column=2,sticky=W)
    Button(text="Save",fg="White",bg="Dark Green",width=10,height=1,command=finreg2).grid(row=7,column=3,sticky=W)
def reg3():
    def finreg3():
        renm = rename.get()
        recp = recap.get()
        recn = recon.get()
        resb = resub.get()
        if renm !="" and recn !="" and resb !="":
             sv = open("Memory.py","a")
             sv.write("\ncon['{}']= '{}'\nsub['{}']= '{}'".format(str(renm),str(recn),str(renm),str(resb)))
             sv.close()
             Label(text="Successfully Registerd!!",fg="Dark Orange").grid(row=4,column=0,sticky=W)
             cav.destroy()
        else:
             Label(text="Unable to Register",fg="red").grid(row=4,column=0,sticky=W)
             Label(text=":").grid(row=4,column=2,sticky=W)
             Button(text="Quit",fg="White",bg="Dark Red",width=10,command=cav.destroy).grid(row=4,column=3,sticky=W)

        
        

   

    Label(text="").grid(row=5,column=0,sticky=W)
    Label(text="Enter Country : ",fg="Blue").grid(row=6,column=0,sticky=W)
    Entry(textvariable=rename).grid(row=6,column=1,sticky=W)

    Label(text="Enter Continent : ",fg="Blue").grid(row=7,column=0,sticky=W)
    Entry(textvariable=recon).grid(row=7,column=1,sticky=W)

    Label(text="Enter Sub Continent : ",fg="Blue").grid(row=8,column=0,sticky=W)
    Entry(textvariable=resub).grid(row=8,column=1,sticky=W)

    Label(text=":").grid(row=8,column=2,sticky=W)
    Button(text="Save",fg="White",bg="Dark Green",width=10,height=1,command=finreg3).grid(row=8,column=3,sticky=W)
   
def ch():
    nm = name.get()
    go = geo.get()
    cp = capc.get()
    Label(text="").grid(row=3,column=0,sticky=W)
    if nm != "" and go == 1 and cp == 1:
        if nm in cap and nm in con and nm in sub:
            Label(text="{} is A Country Found in {}, {},\nAnd Its Capital City {}".format(nm,con[nm],sub[nm],cap[nm]),justify=LEFT,height = 2).grid(row=4,column=0,sticky=W)

        else:
            Label(text="No Full-Info On The Country : ",fg="Red").grid(row=4,column=0,sticky=W)
            Label(text=":").grid(row=4,column=2,sticky=W)
            Button(text="Register",fg="White",bg="Dark Blue",width=10,height=1,command=reg1).grid(row=4,column=3,sticky=W)

    if nm != "" and cp == 1 and go == 0:
        if nm in cap:
            Label(text="The Capital City of {} Is {}".format(nm,cap[nm]),justify=LEFT,height=1).grid(row=4,column=0,sticky=W)
        else:
            Label(text="No Full-Info On The Country : ",fg="Red").grid(row=4,column=0,sticky=W)
            Label(text=":").grid(row=4,column=2,sticky=W)
            Button(text="Register",fg="White",bg="Dark Blue",width=10,height=1,command=reg2).grid(row=4,column=3,sticky=W)

    if nm != "" and go == 1 and cp == 0:
        if nm in con and nm in sub:
            Label(text="{} is Found in {}, {} Subregion".format(nm,con[nm],sub[nm]),justify=LEFT,height=1).grid(row=4,column=0,sticky=W)
        else:
            Label(text="No Full-Info On The Country : ",fg="Red").grid(row=4,column=0,sticky=W)
            Label(text=":").grid(row=4,column=2,sticky=W)
            Button(text="Register",fg="White",bg="Dark Blue",width=10,height=1,command=reg3).grid(row=4,column=3,sticky=W)
            

Label(text="Enter Country : ",fg="Red").grid(row=2,column=0,sticky=W)
Entry(textvariable=name).grid(row=2,column=1,sticky=W)

Label(text="Choose Catagory : ",fg="Dark Blue").grid(row=0,column=0,sticky=W)

Label(text=":").grid(row=0,column=2,sticky=W)
Button(text="Quit",fg="White",bg="Dark Red",width=10,command=cav.destroy).grid(row=0,column=3,sticky=W)
Checkbutton(text="Geography",fg="Dark Blue",variable=geo,).grid(row=1,column=0,sticky=W)
Checkbutton(text="Capital City",fg="Dark Blue",variable=capc).grid(row=1,column=1,sticky=W)

Label(text=":").grid(row=2,column=2,sticky=W)
Button(text="Check",fg="White",bg="Dark Blue",width=10,command=ch).grid(row=2,column=3,sticky=W)
cmenu = Menu()
cmenu.add_cascade(label="Created By X-M triple A Technologies")
cav.config(menu=cmenu)
cav.mainloop()
