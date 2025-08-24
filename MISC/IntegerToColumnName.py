# Integer to Excel Column Name

def convertToTitle(n):
    alphabet = "ZABCDEFGHIJKLMNOPQRSTUVWXY"
    result = ""
    while n:
        char = n % 26
        result += alphabet[char]
        n //= 26
        if char == 0: n-=1
    return result[::-1]