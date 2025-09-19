#Replacing a vowel with the letter "f"
def translate(phrase):
    translation="" 
    for letter in phrase:
        if letter in "AEIOUaeiou":
            if letter.isupper():
                translation=translation +"F"
            else:
                translation=translation +"f"
        else:
            translation= translation + letter
    return translation
print(translate(input("Enter a phrase: ")))