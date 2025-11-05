###############_______________LIBRARY_IMPORTS_______________###############___START
from tkinter import *
from tkmacosx import *
###############_______________LIBRARY_IMPORTS_______________###############___END



###############_______________FILES_IMPORTS_______________###############___START
from playWordle import playWordleGame
from Resources.pythonFiles.auxiliaryFunctions import *
from Resources.pythonFiles.variableStyleSheet import *
###############_______________FILES_IMPORTS_______________###############___END



def selectWordleLength(root, homePage, language):
    ###############_______________VISUAL_CREATION_______________###############___START
    global imageLogo
    imageLogo = createImage('wordleLogo.png', 240, 240)
    global backgroundImage
    backgroundImage = createImage('backgroundWordleBanner.jpeg', 750, 650)
    ###############_______________VISUAL_CREATION_______________###############___END

    backgroundLabel = Label(root, image=backgroundImage)
    backgroundLabel.place(x=-2, y=-2)

    logoLabel = Label(root, image=imageLogo, bg=THEMEGREEN)
    logoLabel.place(x=480, y=375, anchor=CENTER)

    def playWordle(difficulty):
        clearWindow(root)
        playWordleGame(root, homePage, selectWordleLength, imageLogo, difficulty, language)

    def goToHomePage():
        clearWindow(root)
        homePage(root, language)

    def on_5letter_button(e):
        letter5Button.config(bg=PRIMARYGREEN, fg=WHITE)

    def off_5letter_button(e):
        letter5Button.config(bg=WHITE, fg=PRIMARYGREEN)

    def on_6letter_button(e):
        letter6Button.config(bg=PRIMARYGREEN, fg=WHITE)

    def off_6letter_button(e):
        letter6Button.config(bg=WHITE, fg=PRIMARYGREEN)

    def on_7letter_button(e):
        letter7Button.config(bg=PRIMARYGREEN, fg=WHITE)

    def off_7letter_button(e):
        letter7Button.config(bg=WHITE, fg=PRIMARYGREEN)

    def on_exit_button(e):
        exitButton.config(bg=PRIMARYYELLOW, fg=WHITE)

    def off_exit_button(e): 
        exitButton.config(bg=WHITE, fg=PRIMARYYELLOW)

    letter5Button = Button(root, text=translatedText['5letter'][language], font=difficultySelectionFont, bg=WHITE, fg=PRIMARYGREEN, activeforeground=WHITE, activebackground=PRIMARYGREEN, highlightcolor=THEMEGREEN, highlightbackground=THEMEGREEN, width=250, height=70, borderwidth=0, highlightthickness=0, borderless=0, command= lambda *args: playWordle(5))
    letter5Button.bind('<Enter>', on_5letter_button)
    letter5Button.bind('<Leave>', off_5letter_button)
    letter5Button.place(x=55, y=255)

    letter6Button = Button(root, text=translatedText['6letter'][language], font=difficultySelectionFont, bg=WHITE, fg=PRIMARYGREEN, activeforeground=WHITE, activebackground=PRIMARYGREEN, highlightcolor=THEMEGREEN, highlightbackground=THEMEGREEN, width=250, height=70, borderwidth=0, highlightthickness=0, borderless=0, command= lambda *args: playWordle(6))
    letter6Button.bind('<Enter>', on_6letter_button)
    letter6Button.bind('<Leave>', off_6letter_button)
    letter6Button.place(x=55, y=340)

    letter7Button = Button(root, text=translatedText['7letter'][language], font=difficultySelectionFont, bg=WHITE, fg=PRIMARYGREEN, activeforeground=WHITE, activebackground=PRIMARYGREEN, highlightcolor=THEMEGREEN, highlightbackground=THEMEGREEN, width=250, height=70, borderwidth=0, highlightthickness=0, borderless=0, command= lambda *args: playWordle(7))
    letter7Button.bind('<Enter>', on_7letter_button)
    letter7Button.bind('<Leave>', off_7letter_button)
    letter7Button.place(x=55, y=425)

    exitButton = Button(root, text=translatedText['backBT'][language], font=choicePageBackFont, bg=WHITE, fg=PRIMARYYELLOW, activeforeground=WHITE, activebackground=PRIMARYYELLOW, highlightcolor=THEMEGREEN, highlightbackground=THEMEGREEN, width=140, height=40, borderwidth=0, highlightthickness=0, borderless=0, command=goToHomePage)
    exitButton.bind('<Enter>', on_exit_button)
    exitButton.bind('<Leave>', off_exit_button)
    exitButton.place(x=180, y=520, anchor=N)