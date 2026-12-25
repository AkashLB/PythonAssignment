def chkVowel(ch):
    if(ch == 'a' or ch == 'e' or ch == 'i' or ch == 'o' or ch == 'u' or ch == 'A' or ch == 'E' or ch == 'I' or ch == 'O' or ch == 'U'):
        return True
    else:
        return False    

def main():
    ch = input("Enter a character to check if it is vowel or not : ")
    iRet = chkVowel(ch)
    if(iRet == True):
        print("The Given character", ch, "is a Vowel")
    else:
        print("The Given character", ch, "is not a Vowel")

if(__name__ == "__main__"):
    main()