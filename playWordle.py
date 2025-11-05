###############_______________LIBRARY_IMPORTS_______________###############___START
from tkinter import *
from tkmacosx import *
###############_______________LIBRARY_IMPORTS_______________###############___END



###############_______________FILES_IMPORTS_______________###############___START
from Resources.pythonFiles.auxiliaryFunctions import *
from Resources.pythonFiles.variableStyleSheet import *
from classWordle import Wordle
###############_______________FILES_IMPORTS_______________###############___END



def playWordleGame(root, homePage, previousPage, imageLogo, difficulty, language):
###############_______________GLOBAL_VARIABLES_______________###############___START
    global backgroundImage
    backgroundImage = createImage('playBackgroundBanner.jpeg', 750, 650)

    global newWordle
    newWordle = Wordle(language, difficulty)

    global startTime
    startTime = 0

    global wordleFinished
    wordleFinished = False

    global wordleRunning
    wordleRunning = True

    global letterColorDictionnary
    letterColorDictionnary = {GRAY:[], PRIMARYYELLOW:[], PRIMARYGREEN:[]}

    global keyboardDict
    keyboardDict = {}

    global currentBox
    currentBox = [0, 0]

    keyboardLayoutList = [['Q', 'W', 'E', 'R', 'T', 'Y', 'U', 'I', 'O', 'P'], ['A', 'S', 'D', 'F', 'G', 'H', 'J', 'K', 'L'], ['Z', 'X', 'C', 'V', 'B', 'N', 'M']]

    padding = {0:150, 1:173, 2:219}

    global letterBoxes
    letterBoxes = []
###############_______________GLOBAL_VARIABLES_______________###############___END



###############_______________VISUAL_CREATION_______________###############___START
    backgroundLabel = Label(root, image=backgroundImage)
    backgroundLabel.place(x=-2, y=-2)
###############_______________VISUAL_CREATION_______________###############___END



###############_______________WIDGET_ACTIONS_______________###############___START
    def hideWordle():
        global wordleRunning
        global hideFrame
        global secondaryHideFrame
        global resumeButton
        global wordleFinished
        if wordleRunning and not wordleFinished:
            def on_resume_button(e):
                resumeButton.config(bg=PRIMARYGREEN, fg=WHITE)

            def off_resume_button(e):
                resumeButton.config(bg=WHITE, fg=PRIMARYGREEN)

            hideFrame = Frame(root, bg=WHITE, width=430, height=390)
            hideFrame.place(x=375, y=90, anchor=N)
            secondaryHideFrame = Frame(root, bg=WHITE, width=750, height=170)
            secondaryHideFrame.place(x=375, y=650, anchor=S)
            logoLabel = Label(hideFrame, image=imageLogo, bg=WHITE)
            logoLabel.place(x=215, y=172, anchor=CENTER)
            resumeButton = Button(root, text=translatedText['resumeBT'][language], font=startPageFont, bg=WHITE, fg=PRIMARYGREEN, activeforeground=WHITE, activebackground=PRIMARYGREEN, highlightcolor=WHITE, highlightbackground=WHITE, width=380, height=50, borderwidth=0, highlightthickness=0, borderless=0, command=hideWordle)
            resumeButton.bind('<Enter>', on_resume_button)
            resumeButton.bind('<Leave>', off_resume_button)
            resumeButton.place(x=375, y=433, anchor=CENTER)
            wordleRunning = False
        elif not wordleFinished:
            destroyWindow(hideFrame)
            destroyWindow(secondaryHideFrame)
            destroyWindow(resumeButton)
            wordleRunning = True


    def convertTimeToAnalogue(seconds):
        hours = seconds // 3660
        seconds -= hours * 3660
        minutes = seconds // 60
        seconds -= minutes * 60
        if hours < 10:
            hours = '0' + str(hours)
        if minutes < 10:
            minutes = '0' + str(minutes)
        if seconds < 10:
            seconds = '0' + str(seconds)
        return str(hours) + ':' + str(minutes) + ':' + str(seconds)

    def clock():
        global startTime
        global wordleRunning
        global wordleFinished
        if wordleRunning and not wordleFinished:
            startTime += 1
            timer = convertTimeToAnalogue(startTime)
            timerLabel.config(text=timer)
        timerLabel.after(1000, clock)

    def insertLetterInBox(e):
        global newWordle
        global currentBox
        global letterBoxes
        global wordleFinished
        t = e.char
        if currentBox[0] < 6 and currentBox[1] < difficulty and not wordleFinished and wordleRunning:
            if letterBoxes[currentBox[0]][currentBox[1]].config(text=t):
                newWordle.insertLetterToGuess(t)
                if currentBox[1] < difficulty:
                    currentBox[1] += 1

    def pressLetter(letter):
        global newWordle
        global currentBox
        global letterBoxes
        global wordleFinished
        if currentBox[0] < 6 and currentBox[1] < difficulty and not wordleFinished and wordleRunning:
            if letterBoxes[currentBox[0]][currentBox[1]].config(text=letter):
                newWordle.insertLetterToGuess(letter)
                if currentBox[1] < difficulty:
                    currentBox[1] += 1

    def deleteLetterInBox(e=None):
        global newWordle
        global currentBox
        global letterBoxes
        global wordleFinished
        if currentBox[1] > 0 and not wordleFinished and wordleRunning:
            currentBox[1] -= 1
            letterBoxes[currentBox[0]][currentBox[1]].deleteText()
            newWordle.removeLetterFromGuess()

    def confirmWord(e=None):
        global newWordle
        global currentBox
        global letterBoxes
        global wordleFinished
        global letterColorDictionnary
        global keyboardDict
        if currentBox[1] == difficulty and not wordleFinished and wordleRunning:
            answer = newWordle.testSpecificWord()
            if len(answer) == difficulty:
                letters = []
                for i in range(difficulty):
                    letterBoxes[currentBox[0]][i].configColor(answer[i], WHITE)
                    letters.append(letterBoxes[currentBox[0]][i].letter)
                for i in range(difficulty):
                    if letters[i] not in letterColorDictionnary[answer[i]]:
                        letterColorDictionnary[answer[i]].append(letters[i])
                        if answer[i] == PRIMARYGREEN and letters[i] in letterColorDictionnary[PRIMARYYELLOW]: 
                            letterColorDictionnary[PRIMARYYELLOW].remove(letters[i])
                        if  not ((answer[i] == GRAY and (letters[i] in letterColorDictionnary[PRIMARYGREEN] or letters[i] in letterColorDictionnary[PRIMARYYELLOW])) or  (answer[i] == PRIMARYYELLOW and letters[i] in letterColorDictionnary[PRIMARYGREEN])):
                            letterColorDictionnary[answer[i]].append(letters[i])
                            keyboardDict[letters[i]].config(bg=answer[i], fg=WHITE)
                currentBox[0] += 1
                currentBox[1] = 0
                if currentBox[0] >= 6 or newWordle.word.upper() == convertListToString(letters):
                    wordleFinished = True
            else:
                errorButton = Button(root, text=translatedText['unexistentWord'][language], bg=BLACK, fg=WHITE, activebackground=BLACK, activeforeground=WHITE, highlightcolor=WHITE, highlightbackground=WHITE, font=nonWordFont, borderwidth=0, highlightthickness=0, borderless=0)
                errorButton.place(x=375, y=95, anchor=N)
                errorButton.after(2000, lambda *args: destroyWindow(errorButton))

    def goToPreviousPage():
        clearWindow(root)
        previousPage(root, homePage, language)

    def on_pause_button(e):
        pauseResumeButton.config(bg=PRIMARYGREEN, fg=WHITE)

    def off_pause_button(e):
        pauseResumeButton.config(bg=WHITE, fg=PRIMARYGREEN)

    def on_abandon_button(e):
        abandonButton.config(bg=PRIMARYYELLOW, fg=WHITE)

    def off_abandon_button(e):
        abandonButton.config(bg=WHITE, fg=PRIMARYYELLOW)
###############_______________WIDGET_ACTIONS_______________###############___END



###############_______________WIDGETS_DEFINING_______________###############___START
    timerLabel = Button(root, text='00:00:00', font=startPageFont, bg=WHITE, fg=BLACK, activeforeground=BLACK, activebackground=WHITE, highlightcolor=WHITE, highlightbackground=WHITE, width=180, height=50, borderwidth=0, highlightthickness=0, borderless=0)
    timerLabel.place(x=735, y=35, anchor=NE)
    timerLabel.after(1000, clock)

    pauseResumeButton = Button(root, text='⏵/⏸', font=startPageFont, bg=WHITE, fg=PRIMARYGREEN, activeforeground=WHITE, activebackground=PRIMARYGREEN, highlightcolor=WHITE, highlightbackground=WHITE, width=100, height=50, borderwidth=0, highlightthickness=0, borderless=0, command=hideWordle)
    pauseResumeButton.bind('<Enter>', on_pause_button)
    pauseResumeButton.bind('<Leave>', off_pause_button)
    pauseResumeButton.place(x=735, y=90, anchor=NE)

    if difficulty == 5:
        pad = 220
    elif difficulty == 6:
        pad = 189
    elif difficulty == 7:
        pad = 158
    for i in range(6):
        newLine = []
        for j in range(difficulty):
            letterBox = EntryButton(root)
            letterBox.place(x=62*j+pad, y=62*i+105)
            newLine.append(letterBox)
        letterBoxes.append(newLine)
    
    for i in range(3):
        for j in range(len(keyboardLayoutList[i])):
            keyboardDict[keyboardLayoutList[i][j]] = Button(root, text=keyboardLayoutList[i][j], font=keyboardLayoutFont, bg=LIGHTGRAY, fg=BLACK, activebackground=LIGHTGRAY, activeforeground=WHITE, highlightcolor=WHITE, highlightbackground=WHITE, width=40, height=40, borderwidth=0, highlightthickness=0, borderless=0, command=lambda l=i, c=j: pressLetter(keyboardLayoutList[l][c].lower()))
            keyboardDict[keyboardLayoutList[i][j]].place(x=46*j+padding[i], y=46*i+490)

    keyboardDict['Enter'] = Button(root, text=translatedText['enterBT'][language], font=keyboardLayoutFont, bg=LIGHTGRAY, fg=BLACK, activebackground=LIGHTGRAY, activeforeground=WHITE, highlightcolor=WHITE, highlightbackground=WHITE, height=40, borderwidth=0, highlightthickness=0, borderless=0, command=confirmWord)
    keyboardDict['Enter'].place(x=213, y=582, anchor=NE)

    keyboardDict['Delete'] = Button(root, text=translatedText['deleteBT'][language], font=keyboardLayoutFont, bg=LIGHTGRAY, fg=BLACK, activebackground=LIGHTGRAY, activeforeground=WHITE, highlightcolor=WHITE, highlightbackground=WHITE, height=40, borderwidth=0, highlightthickness=0, borderless=0, command=deleteLetterInBox)
    keyboardDict['Delete'].place(x=541, y=582, anchor=NW)

    abandonButton = Button(root, text=translatedText['backBT'][language], font=startPageFont, bg=WHITE, fg=PRIMARYYELLOW, activeforeground=WHITE, activebackground=PRIMARYYELLOW, highlightcolor=WHITE, highlightbackground=WHITE, height=50, borderwidth=0, highlightthickness=0, borderless=0, command=goToPreviousPage)
    abandonButton.bind('<Enter>', on_abandon_button)
    abandonButton.bind('<Leave>', off_abandon_button)
    abandonButton.place(x=15, y=35, anchor=NW)

    root.bind('<Key>', insertLetterInBox)
    root.bind('<BackSpace>', deleteLetterInBox)
    root.bind('<Return>', confirmWord)
###############_______________WIDGETS_DEFINING_______________###############___END