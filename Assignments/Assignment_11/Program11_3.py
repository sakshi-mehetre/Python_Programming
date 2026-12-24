################################################################
#
#   Function Name   :   DisplayDigit
#   Description     :   Accepts one number and prints sum of digits
#   Input           :   124
#   Output          :   7
#   Date            :   24/12/26
#   Author          :   Sakshi Dnyaneshwar Mehetre
#
################################################################

def DisplaySum(iNo):
    iSum = 0

    while(iNo > 0):
        iDigit = iNo % 10
        iSum = iSum + iDigit
        iNo = iNo // 10

    return iSum

def main():
    iValue = int(input("Enter the Number : "))

    iRet = DisplaySum(abs(iValue))

    print("Sum of Digit are :", iRet)

if __name__ == "__main__":
    main()