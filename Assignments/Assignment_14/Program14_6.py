##################################################################################################
#
#   Function Name   :   Odd
#   Description     :   Lambda function which accepts one number and returns True if number is odd otherwise False.
#   Input           :   10
#   Output          :   True
#   Date            :   25/12/26
#   Author          :   Sakshi Dnyaneshwar Mehetre
#
#################################################################################################

Odd = lambda iNo : iNo % 2 != 0

def main():
    iValue = int(input("Enter the Number : "))

    iRet = Odd(iValue)

    print(iRet)

if __name__ == "__main__":
    main()