from tkinter import *
from tkmacosx import *

from random import randint
from PIL import Image, ImageTk


from Resources.pythonFiles.variableStyleSheet import *





class EntryButton:
    def __init__(self, root):
        self.root = root
        self.letter = ''
        self.font = playWordleFont
        self.bg = WHITE
        self.fg = BLACK
        self.activebackground = WHITE
        self.activeforeground = BLACK
        self.width = 60
        self.height = 30
        self.widget = Button(root, font=self.font, width=self.width)
        self.widget.config(relief=FLAT, bg=WHITE, fg=self.fg, activebackground=WHITE, activeforeground=BLACK, highlightbackground=WHITE, highlightcolor=BLACK)

    def config(self, text=''):
        if text in ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']:
            self.widget.config(text=text.upper())
            self.letter = text.upper()
            return True
        return False
    
    def configColor(self, bg, fg):
        self.widget.config(bg=bg, fg=fg, activebackground=bg, activeforeground=fg)

    def deleteText(self):
        self.widget.config(text='')
        self.letter = ''

    def place(self, x, y):
        self.x = x
        self.y = y
        self.widget.place(x=self.x, y=self.y)



def createImage(fileName, width, height):
    image = Image.open(f'Resources/Images/{fileName}')
    image = image.resize((width, height))
    image = ImageTk.PhotoImage(image)
    return image

def selectWord(filePath):
    textFile = open(filePath, 'r')
    listOfWords = textFile.readlines()
    textFile.close()
    return listOfWords[randint(0, len(listOfWords)-1)][:-1]

def isExistingWord(filePath, word):
    textFile = open(filePath, 'r')
    listOfWords = textFile.readlines()
    textFile.close()
    return word + '\n' in listOfWords

def createListFromWord(word):
    tab = []
    for elt in word:
        tab.append([elt, 'W', False]) #elt = letter, '' = status, False = acccounted for
    return tab

def convertListToString(list):
    phrase = ''
    for elt in list:
        phrase += str(elt)
    return phrase


def clearWindow(window):
    for widget in window.winfo_children():
        widget.destroy()

def destroyWindow(root):
    root.destroy()

def translateColoredList(list):
    newList = []
    for i in range(len(list)):
        if i % 3 == 0:
            if list[i] == TGREEN:
                newList.append(PRIMARYGREEN)
            elif list[i] == TYELLOW:
                newList.append(PRIMARYYELLOW)
            elif list[i] == ENDC:
                newList.append(GRAY)
    return newList