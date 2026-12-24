################################################################
#
#   Function Name   :   CountDigit
#   Description     :   Accept one number and prints count of digit in that number.
#   Input           :   1478
#   Output          :   4
#   Date            :   24/12/26
#   Author          :   Sakshi Dnyaneshwar Mehetre
#
################################################################

def CountDigit(iNo):
    iCnt = 0

    while(iNo > 0):
        iNo = iNo // 10
        iCnt = iCnt + 1

    return iCnt

def main():
    iValue = int(input("Enter the Number : "))

    iRet = CountDigit(abs(iValue))

    print("Number of digits are :", iRet)

if __name__ == "__main__":
    main()