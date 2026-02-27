def palindrome(word):
    if word == word[::-1]:
        return True
    else:
        return False
x = "7798338247658278460338648728567428338977"
print(palindrome(x))
print(x[::-1])

x= "2704702208931031198668911301398022074072"
print(palindrome(x))
print(x[::-1])
