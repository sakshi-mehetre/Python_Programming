########################################################################################
#
#   Function Name   :   DisplayFactors
#   Description     :   Accepts one number and prints its factors.
#   Input           :   12
#   Output          :   1 2 3 4 6 12
#   Date            :   24/12/26
#   Author          :   Sakshi Dnyaneshwar Mehetre
#
#########################################################################################

def DisplayFactor(iNo):
    Factors = []

    for i in range(1, iNo + 1):
        if(iNo % i == 0):
            Factors.append(i)

    return Factors

def main():
    iValue = int(input("Enter the Number : "))

    bRet = DisplayFactor(iValue)

    print("Factors are : ",bRet)

if __name__ == "__main__":
    main()