# Excel Column Name to Integer

def columnNameToNumber(columnName):
    res = 0
    for i in range(len(columnName)):
        res = res * 26 + (ord(columnName[i]) - ord('A') + 1)
    return res