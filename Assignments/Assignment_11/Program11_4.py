################################################################
#
#   Function Name   :   Reverse
#   Description     :   accepts one number and prints reverse of that number.
#   Input           :   124
#   Output          :   421
#   Date            :   24/12/26
#   Author          :   Sakshi Dnyaneshwar Mehetre
#
################################################################

def Reverse(iNo):
    iRev = 0

    while(iNo > 0):
        iDigit = iNo % 10
        iRev = (iRev * 10) + iDigit
        iNo = iNo // 10

    return iRev

def main():
    iValue = int(input("Enter the Number : "))

    iRet = Reverse(abs(iValue))

    print("Reverse number is :", iRet)

if __name__ == "__main__":
    main()