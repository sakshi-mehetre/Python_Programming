########################################################################################
#
#   Function Name   :   ChkVowel
#   Description     :   Accepts one character and checks whether it is vowel or consonant.
#   Input           :   a
#   Output          :   It is Vowel
#   Date            :   24/12/26
#   Author          :   Sakshi Dnyaneshwar Mehetre
#
#########################################################################################

def ChkVowel(Char):
    if(Char == 'a' or Char == 'e' or Char == 'i' or Char == 'o' or Char == 'u'):
        return True
    else:
        return False

def main():
    cValue = input("Enter the Character : ")

    bRet = ChkVowel(cValue)

    if(bRet == True):
        print("It is Vowel")
    else:
        print("It is not Consonant")

if __name__ == "__main__":
    main()