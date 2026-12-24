################################################################
#
#   Function Name   :   CheckPalindrome
#   Description     :   Accepts one number and checks whether it is palindrome or not.
#   Input           :   124
#   Output          :   421
#   Date            :   24/12/26
#   Author          :   Sakshi Dnyaneshwar Mehetre
#
################################################################

def ChkPalindrome(iNo):
    iOriginal = iNo
    iRev = 0

    while(iNo > 0):
        iDigit = iNo % 10
        iRev = (iRev * 10) + iDigit
        iNo = iNo // 10

    if(iOriginal == iRev):
        return True
    else:
        return False

def main():
    iValue = int(input("Enter the Number : "))

    bRet = ChkPalindrome(iValue)

    if(bRet == True):
        print("Palindrome")
    else:
        print("Not a Palindrome")

if __name__ == "__main__":
    main()