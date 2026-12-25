########################################################################################
#
#   Function Name   :   DisplayBinary
#   Description     :   accepts one number and prints binary equivalent.
#   Input           :   10
#   Output          :   1010
#   Date            :   25/12/26
#   Author          :   Sakshi Dnyaneshwar Mehetre
#
#########################################################################################

def DisplayBinary(iNo):
    iBinary = ""

    while(iNo > 0):
        iDigit = iNo % 2
        iBinary = str(iDigit) + iBinary
        iNo = iNo // 2

    return iBinary

def main():
    iValue = int(input("Enter the Number : "))

    iRet = DisplayBinary(iValue)

    print("Binary Equivalent is :", iRet)

if __name__ == "__main__":
    main()