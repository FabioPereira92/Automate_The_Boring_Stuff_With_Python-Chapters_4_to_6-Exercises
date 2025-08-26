spam = ['apples', 'bananas', 'tofu', 'cats']

def listToString(list):
    string = ''
    for i in range(0, len(list) - 1):
        string = string + str(list[i]) + ', '
    return string + 'and ' + str(list[-1])

print(listToString(spam))
