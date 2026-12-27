##################################################################################################
#
#   Function Name   :   Divisible
#   Description     :   Lambda function which accepts one number and returns True if divisible by 5.
#   Input           :   25
#   Output          :   True
#   Date            :   25/12/26
#   Author          :   Sakshi Dnyaneshwar Mehetre
#
#################################################################################################

Divisible = lambda iNo : iNo % 5 == 0

def main():
    iValue = int(input("Enter the Number : "))

    iRet = Divisible(iValue)

    print(iRet)

if __name__ == "__main__":
    main()