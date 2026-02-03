import os
os.system('sudo apt install tk curl zsh')
from tkinter import *
def zsh ():
    os.system('sh -c "$(curl -fsSL https://raw.githubusercontent.com/ohmyzsh/ohmyzsh/master/tools/install.sh)"')
    print('installed succesfully')
root=Tk()
l1=Label(root, text='installer for zsh')
l1.grid(column=0,row=0)

b1=Button(root,text='tap to install zsh and ohmyzsh', command=zsh)
b1.grid(column=0,row=1)
root=mainloop()
