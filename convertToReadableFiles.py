def convertToReadableFiles(file):
    f = open(file, 'r')
    word = f.readlines()
    f.close()
    f = open(file, 'w')
    for i in range(0, len(word), 2):
        f.write(word[i].lower())
    f.close()

def eleminateAllDoubles(file):
    f = open(file, 'r')
    word = f.readlines()
    f.close()
    f = open(file, 'w')
    singleWord = []
    for i in range(len(word)):
        if word[i] not in singleWord:
            f.write(word[i].lower())
            singleWord.append(word[i])
    print(len(singleWord))
    f.close()


#convertToReadableFiles('Resources/textFiles/Français/list7LetterWords.txt')
eleminateAllDoubles('Resources/textFiles/Français/list7LetterWords.txt')