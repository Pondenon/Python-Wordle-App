###############_______________LIBRARY_IMPORTS_______________###############___START
from tkinter import *
from tkmacosx import *
###############_______________LIBRARY_IMPORTS_______________###############___END



###############_______________FILES_IMPORTS_______________###############___START
from selectPage import selectWordleLength
from Resources.pythonFiles.auxiliaryFunctions import *
from Resources.pythonFiles.variableStyleSheet import *
###############_______________FILES_IMPORTS_______________###############___END



###############_______________WINDOW_DEFINING_______________###############___START
masterRoot = Tk()
masterRoot.title('Wordle')
masterRoot.geometry('750x650')
masterRoot.resizable(False, False)
###############_______________WINDOW_DEFINING_______________###############___END



###############_______________VISUAL_CREATION_______________###############___START
backgroundImage = createImage('wordleBanner.jpeg', 750, 650)
###############_______________VISUAL_CREATION_______________###############___END



def launchWordleApp(root, langue):
    ###############_______________GLOBAL_VARIABLES_______________###############___START
    global language
    language = langue
    ###############_______________GLOBAL_VARIABLES_______________###############___END



    ###############_______________WIDGET_ACTIONS_______________###############___START
    def changeLanguage():
        global language
        if language == 'English':
            language = 'Français'
        elif language == 'Français':
            language = 'Deutsch'
        elif language == 'Deutsch':
            language = 'Español'
        elif language == 'Español':
            language = 'English'
        languageButton.config(text=translatedText['languageBT'][language])
        playGameButton.config(text=translatedText['newWordle'][language])
        exitButton.config(text=translatedText['exitBT'][language])

    def startWordleOptions():
        clearWindow(root)
        selectWordleLength(root, launchWordleApp, language)

    def on_play_button(e):
        playGameButton.config(bg=PRIMARYGREEN, fg=WHITE)

    def off_play_button(e):
        playGameButton.config(bg=WHITE, fg=PRIMARYGREEN)

    def on_exit_button(e):
        exitButton.config(bg=PRIMARYYELLOW, fg=WHITE)

    def off_exit_button(e):
        exitButton.config(bg=WHITE, fg=PRIMARYYELLOW)
    ###############_______________WIDGET_ACTIONS_______________###############___END



    ###############_______________WIDGETS_DEFINING_______________###############___START
    backgroundLabel = Label(masterRoot, image=backgroundImage)
    backgroundLabel.place(x=-2, y=-2)

    languageButton = Button(root, text=translatedText['languageBT'][language], font=startLanguagePageFont, bg=THEMEGREEN, fg=WHITE, activeforeground=WHITE, activebackground=PRIMARYGREEN, highlightcolor=THEMEGREEN, highlightbackground=THEMEGREEN, width=40, height=30, borderwidth=0, highlightthickness=0, borderless=0, command=changeLanguage)
    languageButton.place(x=705, y=5)

    playGameButton = Button(masterRoot, text=translatedText['newWordle'][language], font=startPageFont, bg=WHITE, fg=PRIMARYGREEN, activeforeground=WHITE, activebackground=PRIMARYGREEN, highlightcolor=THEMEGREEN, highlightbackground=THEMEGREEN, width=330, height=90, borderwidth=0, highlightthickness=0, borderless=0, command=startWordleOptions)
    playGameButton.bind('<Enter>', on_play_button)
    playGameButton.bind('<Leave>', off_play_button)
    playGameButton.place(x=563, y=370, anchor=CENTER)

    exitButton = Button(masterRoot, text=translatedText['exitBT'][language], font=startPageFont, bg=WHITE, fg=PRIMARYYELLOW, activeforeground=WHITE, activebackground=PRIMARYYELLOW, highlightcolor=THEMEGREEN, highlightbackground=THEMEGREEN, width=330, height=90, borderwidth=0, highlightthickness=0, borderless=0, command=lambda *args: destroyWindow(masterRoot))
    exitButton.bind('<Enter>', on_exit_button)
    exitButton.bind('<Leave>', off_exit_button)
    exitButton.place(x=563, y=480, anchor=CENTER)
    ###############_______________WIDGETS_DEFINING_______________###############___END



launchWordleApp(masterRoot, 'English')



###############_______________WINDOW_CLOSING_______________###############___START
masterRoot.mainloop()
###############_______________WINDOW_CLOSING_______________###############___END