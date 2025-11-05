from random import randint

from classGuessWord import GuessWord
from Resources.pythonFiles.auxiliaryFunctions import *

class Wordle:
    def __init__(self, language, difficulty):
        self.word = selectWord(f'Resources/textFiles/{language}/list{str(difficulty)}LetterWords.txt')
        while len(self.word) != difficulty:
            self.word = selectWord(f'Resources/textFiles/{language}/list{str(difficulty)}LetterWords.txt')
        self.wordTests = [GuessWord() for _ in range(6)]
        self.filePath = f'Resources/textFiles/{language}/list{str(difficulty)}LetterWords.txt'
        self.difficulty = difficulty
        self.numberOfGuesses = 0

    def insertLetterToGuess(self, letter):
        self.wordTests[self.numberOfGuesses].insertLetter(letter)

    def removeLetterFromGuess(self):
        self.wordTests[self.numberOfGuesses].deleteLetter()

    def testSpecificWord(self):
        answer = self.wordTests[self.numberOfGuesses].guessSpecificWord(self.filePath, self.word)
        if len(answer) == self.difficulty:
            self.numberOfGuesses += 1
        return answer

    def launch(self):
        if self.numberOfGuesses < len(self.word)+1:
            self.numberOfGuesses += 1
            self.wordTests[self.numberOfGuesses-1].guessWord()
            self.wordTests[self.numberOfGuesses-1].wordComparisonResult(self.filePath, self.word)
            self.displayGuessedWords()
            if self.wordTests[self.numberOfGuesses-1].verifyCorrectWord(self.word):
                print('\nYou Won! :)\n')
            else:
                self.launch()
        else:
            self.revealWord()
            print('\nYou Lossed! :(\n')

    def displayGuessedWords(self):
        print()
        for i in range(self.numberOfGuesses):
            self.wordTests[i].displayGuessedWord()
        #print()

    def revealWord(self):
        print(self.word)