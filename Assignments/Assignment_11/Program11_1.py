################################################################
#
#   Function Name   :   CheckPrime
#   Description     :   Check whether the number is prime or not.
#   Input           :   11
#   Output          :   It is prime number
#   Date            :   24/12/26
#   Author          :   Sakshi Dnyaneshwar Mehetre
#
################################################################

def CheckPrime(iNo):
    if iNo <= 1:
        return False

    if(iNo % 2 != 0):
        return True
    else:
        return False


def main():
    iValue = int(input("Enter the Number : "))

    bRet = CheckPrime(iValue)

    if(bRet == True):
        print("It is Prime Number")
    else:
        print("It is not prime number")

if __name__ == "__main__":
    main()