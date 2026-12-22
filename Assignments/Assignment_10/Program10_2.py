################################################################
#
#   Function Name   :   Sum
#   Description     :   Print Sum of first N natural number.
#   Input           :   5
#   Output          :   15
#   Date            :   23/12/26
#   Author          :   Sakshi Dnyaneshwar Mehetre
#
################################################################

def Sum(iNo):
    iSum = 0
    for i in range(1, iNo + 1):
        iSum = iSum + i

    return iSum

def main():
    iValue = int(input("Enter the Number : "))
    iRet = 0

    iRet = Sum(iValue)
    print("Summation is :",iRet)

if __name__ == "__main__":
    main()