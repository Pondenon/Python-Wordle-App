from Resources.pythonFiles.auxiliaryFunctions import *
from Resources.pythonFiles.variableStyleSheet import *

class GuessWord:
    def __init__(self):
        self.input = ''
        self.result = ''
        self.colorResult = []

    def insertLetter(self, letter):
        self.input += letter

    def deleteLetter(self):
        self.input = self.input[:-1]
    
    def colorInGreen(self, wordLetters):
        for i in range(len(wordLetters)):
            if self.colorResult[i*3+1] == wordLetters[i][0]:
                self.colorResult[i*3] = TGREEN
                wordLetters[i] = [wordLetters[i][0], 'G', True]
        return wordLetters
    
    def colorInYellow(self, word, wordLetters):
        for i in range(len(wordLetters)):
            if self.colorResult[i*3] == ENDC and self.colorResult[i*3+1] in word:
                for j in range(len(wordLetters)):
                    if self.colorResult[i*3+1] == wordLetters[j][0] and wordLetters[j][2] is False:
                        self.colorResult[i*3] = TYELLOW
                        wordLetters[j] = [wordLetters[j][0], 'Y', True]
                        break
        return wordLetters

    def wordComparisonResult(self, filePath, word):
        if len(self.input) == len(word) and isExistingWord(filePath, self.input):
            self.colorResult = ['' for _ in range(len(word)*3)]
            for i in range(0, len(word)*3, 3):
                self.colorResult[i] = ENDC
                self.colorResult[i+1] = self.input[i//3]
                self.colorResult[i+2] = ENDC
            wordLetters = createListFromWord(word) #letter, status, done
            wordLetters = self.colorInGreen(wordLetters)
            wordLetters = self.colorInYellow(word, wordLetters)
            self.result = convertListToString(self.colorResult)
        else:
            self.guessWord()
            self.wordComparisonResult(filePath, word)

    def guessWord(self):
        self.input = input('\nGuess the word: ')

    def guessSpecificWord(self, filePath, word):
        if len(self.input) == len(word) and isExistingWord(filePath, self.input):
            self.colorResult = ['' for _ in range(len(word)*3)]
            for i in range(0, len(word)*3, 3):
                self.colorResult[i] = ENDC
                self.colorResult[i+1] = self.input[i//3]
                self.colorResult[i+2] = ENDC
            wordLetters = createListFromWord(word) #letter, status, done
            wordLetters = self.colorInGreen(wordLetters)
            wordLetters = self.colorInYellow(word, wordLetters)
            return translateColoredList(self.colorResult)
        return []

    def verifyCorrectWord(self, word):
        return self.input == word
    
    def displayGuessedWord(self):
        print(self.result)