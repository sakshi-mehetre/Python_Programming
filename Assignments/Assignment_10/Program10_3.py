################################################################
#
#   Function Name   :   Factorial
#   Description     :   Print Factorial of the given number.
#   Input           :   5
#   Output          :   120
#   Date            :   23/12/26
#   Author          :   Sakshi Dnyaneshwar Mehetre
#
################################################################

def Factorial(iNo):
    iFact = 1
    for i in range(1, iNo + 1):
        iFact = iFact * i
        
    return iFact

def main():
    iValue = int(input("Enter the Number : "))
    iRet = 0

    iRet = Factorial(iValue)
    print("Factorial is :",iRet)

if __name__ == "__main__":
    main()