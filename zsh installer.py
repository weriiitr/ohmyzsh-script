import time
print('this script will request root access from you, just accept it')
time.sleep(5)
import os
os.system('sudo pacman -Sy tk curl zsh')
from tkinter import *
def zsh ():
    os.system('sh -c "$(curl -fsSL https://raw.githubusercontent.com/ohmyzsh/ohmyzsh/master/tools/install.sh)"')
root=Tk()
l1=Label(root, text='installer for zsh')
l1.grid(column=0,row=0)
b1=Button(root,text='tap to install zsh and ohmyzsh', command=zsh)
b1.grid(column=0,row=1)
root=mainloop()
