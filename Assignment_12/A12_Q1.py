#Q1-->WAP which accepts one character and checks whether it is its vowel or consonant.

def check_vowel(char):
    if char.lower() in ("a", "e", "i", "o", "u") and char.upper() in ("A","E", "I", "O", "U"):
        return True
    else:
        return False

def main():
    char = input("Enter a character: ") 

    if len(char) != 1 :
        print("enter single character")
    elif check_vowel(char):
        print("Character is vowel")
    else:
        print("character is consonent")

if __name__ =="__main__":
    main()

